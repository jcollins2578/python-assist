+++
id = "oss-04"
track = "open-source"
title = "Choosing a license"
minutes = 20
+++

Code with no license is not free to use: copyright law reserves every right to the author,
so nobody may legally copy, change or share it. A **license** grants those rights on your
terms. Choosing one is a short decision with long effects, so make it on purpose. This lesson
explains the common choices; it is not legal advice.

## Try it

1. Compare licenses side by side at https://choosealicense.com.
2. In `parcel-tools`, run `pyassist add license`. It adds the MIT license, with your name
   from `git config user.name` on the copyright line.
3. Look at the licenses of what you depend on: `uv tree` lists the packages, and each
   one's page on https://pypi.org shows its license.
4. Read how Python Assist itself is licensed, at the end of its README.

## Key ideas

- **Permissive** licenses, such as MIT and Apache-2.0, let anyone use your code, even in
  closed products, as long as they keep the notice. Apache-2.0 adds an explicit patent grant.
- **Copyleft** licenses, such as GPL-3.0, require that changed versions be shared under
  the same license. LGPL applies that rule to the library itself, not to programs that
  merely use it.
- Your dependencies' licenses travel with your project. A permissive project can use LGPL
  packages, but must say so: Python Assist's README names one.
- Text and code can differ: Python Assist uses MIT for code and CC BY 4.0 for lesson text.
- `doctor` counts a project without a `LICENSE` file as unfinished, with good reason.

## Check yourself

1. What may others do with code that has no license at all?
2. What is the main difference between MIT and GPL-3.0?
