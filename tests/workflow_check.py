from pathlib import Path
import subprocess
import shutil
import yaml

bash = Path(__import__('os').environ.get('ProgramFiles','/nonexistent')) / Path('Git/bin/bash.exe')
for file in sorted(Path('.github/workflows').glob('*.yml')):
    config = yaml.load(file.read_text(),Loader=yaml.BaseLoader)
    assert config['on'] and config['permissions']['contents']=='read'
    for job in config['jobs'].values():
        for step in job['steps']:
            if 'run' in step:
                subprocess.run([str(bash) if bash.exists() else shutil.which('bash'),'-n'],
                               input=step['run'],text=True,check=True)
    print(file.name,'PASS YAML parsing and Bash syntax')
