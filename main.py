import os


text = (
    "I renamed every variable to data2 to streamline code review. "
    "A single 'What is this?' now covers the entire diff."
)
assert 1 <= len(text) <= 200

out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as output:
    output.write(text)
