# Antigravity terminal waits

Start the command once from the intended project directory. For a headless task use the role resolved by `../kin-studio/config.py`: `agy -p "<self-contained prompt>" --model <resolved-model>`. Keep stdout/stderr in a private task log when verbose, retain the terminal process handle and wait for its real exit status.

A tool timeout does not mean the process failed. Continue waiting on the existing handle; do not start another copy or infer success from a launcher exit. Use independent work while the process runs and provide meaningful progress when required by the host. Inspect logs after completion, or earlier when a concrete failure needs diagnosis. If the handle is lost, verify the process and artifacts before retrying. Stop only processes started for this task.
