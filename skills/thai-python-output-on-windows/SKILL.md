---
name: Thai Python output on Windows
description: Run Python scripts that print or write Thai text on this Windows
  machine without UnicodeEncodeError, using the -I -X utf8 flag combination. Use
  it for any build, render, or check script whose output includes Thai
  characters.
---

## Goal
Run a Python script that handles Thai text on this Windows machine so it finishes without encoding errors.

## Procedure
1. Launch the script with `python -I -X utf8 <script.py> [args]`. Run it from its job folder, or pass full paths for input and output files.
   - `-X utf8` switches Python to UTF-8 for stdout, stderr, and default file encoding. The default console code page (cp1252) otherwise raises UnicodeEncodeError on Thai characters, even when the logic is correct.
   - `-I` isolates the run: it drops the script's folder and the current directory from `sys.path`, so a stray file such as `json.py` cannot shadow a standard module.
2. For inline code, pipe a heredoc into the same flags: `python -I -X utf8 - <<'EOF' ... EOF`. Quote the delimiter so the shell does not expand the text.
3. When reading or writing text files, pass `encoding="utf-8"` explicitly, for example `io.open(path, encoding="utf-8")`. Do not depend on the locale default.
4. Check the exit code. Exit 0 with the expected output means the run succeeded.

## Pitfalls
- Do not rely on `PYTHONIOENCODING=utf-8` together with `-I`. `-I` implies `-E`, which ignores all `PYTHON*` environment variables, so the setting has no effect and the run still fails. Use `-X utf8` instead, because it is a command-line option.
- Do not use `PYTHONUTF8=1` with `-I` for the same reason. Put the flag on the command line.
- Do not import helper modules by bare name from the script folder under `-I`, because that folder is no longer on `sys.path`. Use `importlib` with a full path, or inline the helper.
- Do not treat a Thai-output failure as a logic bug. Fix the invocation first, then re-check the logic.

## Checking the result
- Confirm the run exits 0 and that the Thai text in the output matches the source string, with no replacement characters or mojibake.
- If the script writes files, reopen one with `encoding="utf-8"` and confirm the Thai text reads correctly.
- If a script asserts text lengths or layout, run it once without `--overwrite` or other write flags first, then rerun with them.

## Output
Report the exact command used, the exit status, and any file paths produced. Keep the report short.
