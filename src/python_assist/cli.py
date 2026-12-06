"""The ``pyassist`` command: look up, learn, explore, practice and check."""

from __future__ import annotations

import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Annotated

import typer
from rich.console import Console
from rich.markdown import Markdown
from rich.markup import escape
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table

from python_assist import (
    __version__,
    anki,
    doctor,
    lessons,
    notebooks,
    practice,
    progress,
    runner,
    search,
)
from python_assist.content import Command, Content, Exercise, Lesson, packaged
from python_assist.explain import explain
from python_assist.paths import home

console = Console()
app = typer.Typer(
    help="Learn Python and Claude Code, explore concepts live, and check your projects.",
    add_completion=False,
    rich_markup_mode="rich",
)

TOOL_LABELS = {
    "claude-code": "Claude Code",
    "python": "Python",
    "uv": "uv",
    "git": "git",
    "gh": "GitHub CLI",
    "powershell": "PowerShell",
    "marimo": "marimo",
    "ruff": "ruff",
    "pytest": "pytest",
    "vscode": "VS Code",
}
LEVEL_STYLES = {doctor.OK: "green", doctor.FIX: "red", doctor.TIP: "yellow"}


# Look up ----------------------------------------------------------------------------------


def _where(command: Command) -> str:
    if command.tool == "claude-code":
        return " + ".join(command.where)
    return TOOL_LABELS.get(command.tool, command.tool)


def show_matches(query: str, matches: list[search.Match], content: Content) -> None:
    """Print ranked matches, then the details of the best one."""
    if not matches:
        console.print(
            f'Nothing matches "{escape(query)}". Try other words, or a command name such as '
            "/resume or git status."
        )
        return
    table = Table(box=None, show_header=False, padding=(0, 2, 0, 0), pad_edge=False)
    table.add_column(style="bold cyan", no_wrap=True)
    table.add_column(overflow="fold")
    table.add_column(style="dim", no_wrap=True)
    for match in matches:
        command = match.command
        table.add_row(escape(command.syntax), escape(command.summary), escape(_where(command)))
    console.print(table)

    best = matches[0].command
    console.print()
    console.print(f"[bold]{escape(best.syntax)}[/bold]")
    if best.details:
        console.print(escape(best.details))
    if best.example != best.syntax:
        console.print(f"Example: [green]{escape(best.example)}[/green]")
    if best.aliases:
        console.print(f"Also written: {escape(', '.join(best.aliases))}")
    label = TOOL_LABELS.get(best.tool, best.tool)
    console.print(
        f"[dim]Checked with {escape(label)} {escape(best.checked)}: {escape(best.source)}[/dim]"
    )
    lesson = content.lessons.get(best.lesson)
    if lesson:
        console.print(
            f"Lesson {lesson.id}: {escape(lesson.title)}  [dim](pyassist learn {lesson.id})[/dim]"
        )


@app.command()
def how(
    query: Annotated[
        list[str],
        typer.Argument(
            help='What you want to do, in your own words, or a command such as "/resume". '
            'Quote anything that starts with a dash: "claude -c".',
            show_default=False,
        ),
    ],
    tool: Annotated[
        str | None,
        typer.Option(help="Only one tool: claude-code, python, uv, git, gh, powershell, marimo."),
    ] = None,
    limit: Annotated[int, typer.Option(help="How many results to show.")] = 6,
) -> None:
    """Find the command for something you want to do."""
    content = packaged()
    text = " ".join(query)
    show_matches(text, search.search(text, content.commands, limit=limit, tool=tool), content)


# Learn ------------------------------------------------------------------------------------


def _show_lesson(lesson: Lesson, content: Content, finished: set[str]) -> None:
    track = content.track_of(lesson)
    heading = f"Track {track.number}: {track.title}" if track else lesson.track
    status = "finished" if lesson.id in finished else f"about {lesson.minutes} minutes"
    title = f"[bold]{escape(lesson.title)}[/bold]"
    subtitle = f"[dim]{escape(heading)} | {lesson.id} | {status}[/dim]"
    console.print(Panel.fit(f"{title}\n{subtitle}", border_style="cyan"))
    console.print(Markdown(lesson.body))
    rows = [command for command in map(content.command, lesson.commands) if command]
    if rows:
        table = Table(
            title="Commands in this lesson",
            title_justify="left",
            title_style="bold",
            box=None,
            show_header=False,
            padding=(0, 2, 0, 0),
        )
        table.add_column(style="bold cyan", no_wrap=True)
        table.add_column(overflow="fold")
        for command in rows:
            table.add_row(escape(command.syntax), escape(command.summary))
        console.print()
        console.print(table)
    if lesson.exercise:
        console.print(
            f"\n[dim]Pass the exercise (pyassist practice {lesson.exercise}, then pyassist check) "
            "and this lesson is marked as finished.[/dim]"
        )
    else:
        console.print(f"\n[dim]Finished? pyassist learn {lesson.id} --done[/dim]")


def _list_lessons(content: Content, finished: set[str]) -> None:
    for track in content.tracks:
        if not track.lessons:
            continue
        console.print(f"[bold]Track {track.number}: {escape(track.title)}[/bold]")
        for lesson_id in track.lessons:
            lesson = content.lessons[lesson_id]
            mark = "[green]done[/green]" if lesson_id in finished else "    "
            console.print(
                f"  {mark}  {lesson_id}  {escape(lesson.title)}  [dim]{lesson.minutes} min[/dim]"
            )
    later = [track for track in content.tracks if not track.lessons]
    if later:
        names = ", ".join(f"Track {track.number} ({track.title})" for track in later)
        console.print(f"[dim]Coming in later versions: {escape(names)}[/dim]")


@app.command()
def learn(
    lesson_id: Annotated[
        str | None,
        typer.Argument(help="A lesson id such as setup-02, or its number.", show_default=False),
    ] = None,
    list_all: Annotated[
        bool, typer.Option("--list", help="List every lesson and what you have finished.")
    ] = False,
    done: Annotated[bool, typer.Option("--done", help="Mark the lesson as finished.")] = False,
    undo: Annotated[bool, typer.Option("--undo", help="Mark the lesson as not finished.")] = False,
) -> None:
    """Show your next lesson, or the one you name."""
    content = packaged()
    finished = progress.done_lessons()
    if list_all:
        _list_lessons(content, finished)
        return
    if lesson_id is None:
        lesson = lessons.next_lesson(content, finished)
        if lesson is None:
            console.print("You have finished every lesson in this version. More tracks are coming.")
            return
    else:
        lesson = lessons.find(content, lesson_id)
        if lesson is None:
            console.print(
                f'No lesson matches "{escape(lesson_id)}". See them all: pyassist learn --list'
            )
            raise typer.Exit(1)
    if done:
        progress.mark_done(lesson.id)
        console.print(f"Marked {lesson.id} as finished.")
        following = lessons.next_lesson(content, progress.done_lessons())
        if following:
            console.print(
                f"Next: {following.id}, {escape(following.title)}  [dim](pyassist learn)[/dim]"
            )
        return
    if undo:
        progress.mark_not_done(lesson.id)
        console.print(f"Marked {lesson.id} as not finished.")
        return
    _show_lesson(lesson, content, finished)


# Explore ----------------------------------------------------------------------------------


def _list_notebooks(content: Content) -> None:
    table = Table(box=None, header_style="bold", padding=(0, 2, 0, 0), pad_edge=False)
    table.add_column("Concept", style="bold cyan", no_wrap=True)
    table.add_column("Group", style="dim", no_wrap=True)
    table.add_column("What you can try", overflow="fold")
    for notebook in content.notebooks:
        table.add_row(notebook.id, escape(notebook.group), escape(notebook.summary))
    console.print(table)
    console.print("[dim]Open one: pyassist explore <concept>[/dim]")


@app.command()
def explore(
    concept: Annotated[
        str | None,
        typer.Argument(help="A concept such as lists or functions.", show_default=False),
    ] = None,
    fresh: Annotated[
        bool, typer.Option("--fresh", help="Replace your copy with the original.")
    ] = False,
    headless: Annotated[
        bool, typer.Option("--headless", help="Start marimo without opening a browser.")
    ] = False,
    port: Annotated[int | None, typer.Option(help="Port for marimo's server.")] = None,
    path_only: Annotated[
        bool, typer.Option("--path", help="Print the path of your copy instead of opening it.")
    ] = False,
) -> None:
    """Open a Python concept as a live notebook you can change."""
    content = packaged()
    if concept is None:
        _list_notebooks(content)
        return
    notebook = notebooks.find(concept, content.notebooks)
    if notebook is None:
        console.print(f'No notebook matches "{escape(concept)}".')
        _list_notebooks(content)
        raise typer.Exit(1)
    copy = notebooks.workspace_copy(notebook, fresh=fresh)
    if path_only:
        typer.echo(str(copy))
        return
    console.print(f"Opening [bold]{escape(notebook.title)}[/bold] in marimo.")
    console.print(f"[dim]Your copy: {escape(str(copy))}[/dim]")
    console.print(
        "[dim]Change any cell and the cells that use it run again. Stop with Ctrl+C.[/dim]"
    )
    raise typer.Exit(notebooks.launch(copy, headless=headless, port=port))


# Practice ---------------------------------------------------------------------------------


def _exercise_for(content: Content, name: str | None, *, move_on: bool) -> Exercise | None:
    """The exercise you named, else the one you are on, else the next one to do.

    With ``move_on``, an exercise you have already passed gives way to the next one.
    """
    if name:
        return practice.find(content, name)
    passed = progress.passed_exercises()
    current = progress.setting("current_exercise")
    if current in content.exercises and not (move_on and current in passed):
        return content.exercises[current]
    return practice.next_exercise(content, passed)


def _open_in_editor(folder: Path) -> None:
    code = shutil.which("code")
    if code is None:
        console.print(f"[dim]VS Code's `code` command was not found. Open {folder} yourself.[/dim]")
        return
    subprocess.Popen([code, str(folder)])


def _print_explanation(text: str) -> None:
    found = explain(text)
    if found is None:
        last = text.strip().splitlines()[-1] if text.strip() else text
        console.print(escape(last), highlight=False)
        return
    where = f" ({found.location})" if found.location else ""
    console.print(
        f"[bold]{escape(found.error)}[/bold]{escape(where)}: {escape(found.message)}",
        highlight=False,
    )
    console.print(f"[yellow]{escape(found.advice)}[/yellow]")


def _print_report(report: practice.CheckReport) -> None:
    if report.problem:
        console.print("[red]The checks could not run yet.[/red]")
        _print_explanation(report.problem)
        return
    advised: set[str] = set()
    for result in report.results:
        label = escape(result.doc or result.name)
        if result.outcome == "passed":
            console.print(f"  [green]pass[/green]  {label}", highlight=False)
            continue
        console.print(f"  [red]fail[/red]  {label}", highlight=False)
        for line in result.message.splitlines()[:3]:
            console.print(f"        [dim]{escape(line)}[/dim]", highlight=False)
        found = explain(result.message)
        # Explain each kind of error once; an AssertionError's own lines already say enough.
        if found and found.error != "AssertionError" and found.error not in advised:
            advised.add(found.error)
            console.print(f"        [yellow]{escape(found.advice)}[/yellow]")


@app.command("practice")
def practice_command(
    exercise_id: Annotated[
        str | None,
        typer.Argument(help="An exercise id such as py-01, or its number.", show_default=False),
    ] = None,
    fresh: Annotated[
        bool, typer.Option("--fresh", help="Start again from the original starter file.")
    ] = False,
    open_folder: Annotated[
        bool, typer.Option("--open", help="Open the exercise folder in VS Code.")
    ] = False,
) -> None:
    """Set up an exercise and show what to write."""
    content = packaged()
    exercise = _exercise_for(content, exercise_id, move_on=True)
    if exercise is None:
        if exercise_id:
            console.print(f'No exercise matches "{escape(exercise_id)}".')
            raise typer.Exit(1)
        console.print("You have passed every exercise in this version. More are coming.")
        return
    target = practice.prepare(exercise, fresh=fresh)
    progress.set_setting("current_exercise", exercise.id)
    console.print(
        Panel.fit(
            f"[bold]{escape(exercise.title)}[/bold]\n"
            f"[dim]exercise {exercise.id} | lesson {exercise.lesson}[/dim]",
            border_style="green",
        )
    )
    console.print(Markdown(exercise.task))
    console.print(f"\nYour file: [bold]{escape(str(target))}[/bold]")
    console.print(
        "[dim]Edit it and save, then run: pyassist check. Stuck? pyassist hint. "
        f"The checks are in {escape(exercise.test_name)} next to it.[/dim]"
    )
    if open_folder:
        _open_in_editor(target.parent)


@app.command("check")
def check_command(
    exercise_id: Annotated[
        str | None,
        typer.Argument(
            help="An exercise id; by default the one you are working on.", show_default=False
        ),
    ] = None,
) -> None:
    """Run the checks on your exercise and say what is still missing."""
    content = packaged()
    exercise = _exercise_for(content, exercise_id, move_on=False)
    if exercise is None:
        console.print("No exercise to check. Start one with: pyassist practice")
        raise typer.Exit(1)
    progress.set_setting("current_exercise", exercise.id)
    console.print(f"Checking [bold]{escape(exercise.title)}[/bold] ({exercise.id})")
    report = practice.check(exercise)
    progress.record_attempt(exercise.id, report.passed)
    _print_report(report)
    console.print()
    if report.passed:
        progress.mark_done(exercise.lesson)
        console.print(
            f"[bold green]All {report.total} checks pass.[/bold green] "
            f"Lesson {exercise.lesson} is marked as finished."
        )
        following = lessons.next_lesson(content, progress.done_lessons())
        if following:
            console.print(
                f"Next: {following.id}, {escape(following.title)}  [dim](pyassist learn)[/dim]"
            )
        return
    if not report.problem:
        console.print(f"{report.passed_count} of {report.total} checks pass. Stuck? pyassist hint")
    raise typer.Exit(1)


@app.command("hint")
def hint_command(
    exercise_id: Annotated[
        str | None,
        typer.Argument(
            help="An exercise id; by default the one you are working on.", show_default=False
        ),
    ] = None,
) -> None:
    """Show the next hint for your exercise, one at a time."""
    content = packaged()
    exercise = _exercise_for(content, exercise_id, move_on=False)
    if exercise is None:
        console.print("No exercise yet. Start one with: pyassist practice")
        raise typer.Exit(1)
    total = len(exercise.hints)
    if progress.hints_shown(exercise.id) >= total:
        console.print(f"You have seen all {total} hints for {exercise.id}:")
        for number, hint in enumerate(exercise.hints, start=1):
            console.print(Markdown(f"{number}. {hint}"))
        if exercise.notebook:
            console.print(
                f"[dim]Still stuck? Reopen the notebook (pyassist explore {exercise.notebook}), "
                "or ask Claude Code, in the Learning output style, to explain without writing "
                "it for you.[/dim]"
            )
        return
    shown = progress.take_hint(exercise.id, total)
    console.print(f"[bold]Hint {shown} of {total}[/bold] for {exercise.id}")
    console.print(Markdown(exercise.hints[shown - 1]))


# Try --------------------------------------------------------------------------------------


def _print_run(file: Path, result: runner.RunResult, timeout: float) -> None:
    stamp = datetime.now().strftime("%H:%M:%S")
    console.rule(f"[dim]{stamp}  {escape(file.name)}[/dim]", align="left")
    if result.stdout:
        console.print(escape(result.stdout.rstrip()), highlight=False, soft_wrap=True)
    if result.timed_out:
        console.print(
            f"[red]Still running after {timeout:.0f} seconds, so it was stopped.[/red] "
            "Look for a loop that never ends."
        )
        return
    if result.returncode == 0:
        console.print(f"[green]Finished[/green] in {result.seconds:.2f} s")
        return
    if result.stderr:
        console.print(
            f"[red]{escape(result.stderr.rstrip())}[/red]", highlight=False, soft_wrap=True
        )
    if result.explanation:
        console.print()
        _print_explanation(result.stderr)


@app.command("try")
def try_command(
    file: Annotated[Path, typer.Argument(help="The Python file to run.")],
    watch_mode: Annotated[
        bool, typer.Option("--watch", help="Run it again every time you save it.")
    ] = False,
    timeout: Annotated[float, typer.Option(help="Stop a run after this many seconds.")] = 120,
) -> None:
    """Run a Python file and explain any error; with --watch, again on every save."""
    if not file.is_file():
        console.print(f"{escape(str(file))} is not a file.")
        raise typer.Exit(2)
    if not watch_mode:
        result = runner.run_once(file, timeout)
        _print_run(file, result, timeout)
        raise typer.Exit(0 if result.returncode == 0 else 1)
    console.print(f"[dim]Watching {escape(file.name)}: save it to run again, Ctrl+C to stop.[/dim]")
    try:
        runner.watch(file, lambda result: _print_run(file, result, timeout), timeout=timeout)
    except KeyboardInterrupt:
        console.print("\nStopped watching.")


# Cards and status -------------------------------------------------------------------------


@app.command("cards")
def cards_command(
    out: Annotated[
        Path | None, typer.Option(help="Where to write the .apkg file.", show_default=False)
    ] = None,
) -> None:
    """Export the review cards as an Anki deck file."""
    content = packaged()
    target = out or home() / "python-assist.apkg"
    total = anki.build(content.decks, target)
    console.print(f"{total} cards in {len(content.decks)} decks: {escape(str(target))}")
    console.print(
        "[dim]In Anki: File > Import, then choose the file. Importing again later updates "
        "the cards instead of duplicating them.[/dim]"
    )


@app.command("status")
def status_command() -> None:
    """Show your progress, and where your files are kept."""
    content = packaged()
    done = progress.done_lessons() & set(content.lessons)
    passed = progress.passed_exercises() & set(content.exercises)
    following = lessons.next_lesson(content, done)
    current = progress.setting("current_exercise")
    table = Table(box=None, show_header=False, padding=(0, 2, 0, 0))
    table.add_column(style="bold", no_wrap=True)
    table.add_column(overflow="fold")
    lesson_text = f"{len(done)} of {len(content.lessons)} finished"
    if following:
        lesson_text += f"; next: {following.id}, {following.title}"
    exercise_text = f"{len(passed)} of {len(content.exercises)} passed"
    if current:
        exercise_text += f"; current: {current}"
    table.add_row("Lessons", escape(lesson_text))
    table.add_row("Exercises", escape(exercise_text))
    table.add_row("Your files", escape(str(home())))
    console.print(table)


# Doctor -----------------------------------------------------------------------------------


def _print_findings(findings: list[doctor.Finding]) -> None:
    for finding in findings:
        style = LEVEL_STYLES[finding.level]
        line = f"  [{style}]{finding.level:<4}[/{style}]  {escape(finding.message)}"
        if finding.action:
            line += f"  [dim]->[/dim]  {escape(finding.action)}"
        console.print(line, highlight=False)


@app.command("doctor")
def doctor_command(
    path: Annotated[Path, typer.Argument(help="The project folder to check.")] = Path("."),
    run_tests: Annotated[
        bool, typer.Option("--run-tests", help="Also run the project's tests with uv run pytest.")
    ] = False,
    machine: Annotated[
        bool, typer.Option("--machine/--no-machine", help="Also check this computer's setup.")
    ] = True,
) -> None:
    """Check a project for what an open-source Python project needs."""
    if not path.is_dir():
        console.print(f"{escape(str(path))} is not a folder.")
        raise typer.Exit(2)
    project = doctor.check_project(path, run_tests=run_tests)
    console.print(f"[bold]Project[/bold]  {escape(str(path.resolve()))}")
    _print_findings(project)
    if machine:
        console.print("\n[bold]This computer[/bold]")
        _print_findings(doctor.check_machine())
    to_fix = doctor.fixes(project)
    console.print()
    if to_fix:
        console.print(
            f"[bold]{len(to_fix)} to fix[/bold] before this is a complete open-source project."
        )
        raise typer.Exit(1)
    console.print("[bold green]Project checks pass.[/bold green]")


# Menu -------------------------------------------------------------------------------------


def menu() -> None:
    """The menu shown when ``pyassist`` runs without a command."""
    content = packaged()
    console.print(
        Panel.fit(
            f"[bold]Python Assist[/bold] {__version__}\n"
            "Learn Python and Claude Code, explore concepts live, check your projects.",
            border_style="cyan",
        )
    )
    options = (
        ("1", "Look up a command", 'pyassist how "..."'),
        ("2", "Learn: your next lesson", "pyassist learn"),
        ("3", "Explore a concept", "pyassist explore"),
        ("4", "Practice: your exercise", "pyassist practice"),
        ("5", "Check your exercise", "pyassist check"),
        ("6", "Your progress", "pyassist status"),
        ("7", "Check a project", "pyassist doctor"),
        ("q", "Quit", ""),
    )
    try:
        while True:
            console.print()
            for key, label, shortcut in options:
                console.print(f"  [bold]{key}[/bold]  {label:<26}[dim]{escape(shortcut)}[/dim]")
            choice = Prompt.ask("Choose", choices=[key for key, _, _ in options], default="q")
            if choice == "q":
                return
            if choice == "1":
                query = Prompt.ask("What do you want to do")
                if query.strip():
                    show_matches(query, search.search(query, content.commands), content)
            elif choice == "2":
                learn()
            elif choice == "3":
                _list_notebooks(content)
                name = Prompt.ask(
                    "Which concept (Enter to go back)", default="", show_default=False
                )
                if name.strip():
                    try:
                        explore(name)
                    except typer.Exit:
                        pass
            elif choice == "4":
                practice_command()
            elif choice == "5":
                try:
                    check_command()
                except typer.Exit:
                    pass
            elif choice == "6":
                status_command()
            elif choice == "7":
                folder = Prompt.ask("Project folder", default=".")
                try:
                    doctor_command(Path(folder))
                except typer.Exit:
                    pass
    except (EOFError, KeyboardInterrupt):
        console.print()


@app.callback(invoke_without_command=True)
def root(
    ctx: typer.Context,
    version: Annotated[
        bool, typer.Option("--version", help="Show the version and exit.", is_eager=True)
    ] = False,
) -> None:
    """Learn Python and Claude Code, explore concepts live, and check your projects.

    Run it without a command for a menu.
    """
    if version:
        console.print(f"Python Assist {__version__}")
        raise typer.Exit()
    if ctx.invoked_subcommand is None:
        menu()


def main() -> None:
    """Entry point for the ``pyassist`` command."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            reconfigure(errors="replace")
    app()
