+++
id = "setup-01"
track = "setup"
title = "PowerShell essentials"
minutes = 15
commands = [
    "ps-get-location",
    "ps-set-location",
    "ps-get-childitem",
    "ps-new-folder",
    "ps-get-content",
    "ps-remove-item",
    "ps-get-command",
    "ps-path",
    "ps-execution-policy",
    "vscode-open",
]
+++

The terminal is where you run Python, git and Claude Code. On Windows that is
PowerShell, usually inside Windows Terminal. This lesson covers the commands you will
use every day.

## Where am I?

Every command runs in a folder: the current location. The prompt shows it:

```text
PS C:\Users\you>
```

`Get-Location` prints it, `Set-Location` (or `cd`) moves, and `Get-ChildItem` (or `ls`)
lists what is there:

```powershell
Get-Location
Set-Location $HOME
Get-ChildItem
cd ..
```

- `$HOME` is your own folder, such as `C:\Users\you`.
- `..` means the folder above; `.` means this folder.
- Put quotes around a path with spaces: `cd "C:\Program Files"`.
- Press **Tab** to complete a file or folder name; press it again to cycle through matches.

## Files and folders

```powershell
New-Item -ItemType Directory practice      # make a folder (mkdir works too)
Set-Location practice
Set-Content hello.txt "Hello from PowerShell"
Get-Content hello.txt                      # print a file (cat works too)
Remove-Item hello.txt -WhatIf              # show what would be deleted
```

`Remove-Item` does not use the Recycle Bin. Add `-WhatIf` first whenever you are unsure.

## Which program answers?

When you type a name such as `python`, Windows searches the folders listed in `PATH`
and runs the first match. `Get-Command` tells you which one that is:

```powershell
Get-Command python
$env:PATH -split ';'
```

Other apps sometimes put their own Python on `PATH`. If `Get-Command python` points
inside another program's folder, such as an image editor or a GIS package, do not use it
for your projects. Lesson setup-02 shows the fix: run Python through uv.

## Why Activate.ps1 may be blocked

Many Python guides say to "activate" a virtual environment with
`.venv\Scripts\Activate.ps1`. On Windows that script runs only if PowerShell's script
policy allows it:

```powershell
Get-ExecutionPolicy -List
```

If every level says `Undefined`, Windows applies `Restricted` and the script is blocked.
You do not need to change that: `uv run` runs commands inside the environment without
activating it. The policy is a security setting, so change it only if you have a reason.

## Open the folder in VS Code

```powershell
code .
```

## Try it

1. Make a folder called `practice` and move into it.
2. Create a text file with `Set-Content`, print it, then delete it, using `-WhatIf` first.
3. Run `Get-Command python` and note which program answers.
4. Run `Get-ExecutionPolicy -List` and work out which policy applies to you.
5. Open the folder in VS Code with `code .`.
