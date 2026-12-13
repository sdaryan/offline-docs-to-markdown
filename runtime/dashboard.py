"""Rich console views. Imported only after the dependency check."""
from rich.console import Console, Group
from rich.live import Live
from rich.panel import Panel
from rich.progress_bar import ProgressBar
from rich.spinner import Spinner
from rich.table import Table
from rich.text import Text

GREEN = '#57efae'
BLUE = '#81caff'
GRAY = '#a3bacb'
RED = '#ff988c'


def steps(active):
    row = Table.grid(expand=True, padding=(0, 1))
    row.add_row(*(Text(f'0{i} {label}', style='bold ' + (GREEN if i <= active else GRAY))
                  for i, label in enumerate(('Start', 'Input', 'Convert', 'Save'), 1)))
    return row


class Dashboard:
    def __init__(self):
        self.console = Console(highlight=False)

    def welcome(self, help_text):
        header = Text('>_  Offline Docs to Markdown', style='bold ' + GREEN)
        header.append('   /   CMD', style=BLUE)
        self.console.print(Panel(Group(header, Text('Offline conversion enabled', style=GRAY), steps(2)),
                                 border_style=GREEN))
        self.console.print(Panel(Text(help_text, style=GRAY), title='Supported inputs',
                                 title_align='left', border_style=BLUE))

    def prompt(self):
        self.console.print('Drag and drop files or folders here, then press ENTER.', style='bold '+GREEN)
        return self.console.input('Or type a local path (Q to quit) > ').strip()

    def view(self, path, index, count, stage):
        done = index * 3 + stage
        total = count * 3
        grid = Table.grid(expand=True, padding=(0, 2))
        grid.add_column(ratio=1)
        grid.add_column(ratio=1)
        grid.add_row(Text('SOURCE', style=BLUE), Text('OUTPUT', style=GREEN))
        grid.add_row(Text(path.name), Text('Markdown / UTF-8'))
        line = Table.grid(expand=True, padding=(0, 1))
        line.add_column(width=15)
        line.add_column(ratio=1)
        line.add_column(width=5)
        label = ('Opening', 'Converting', 'Saving')[stage]
        line.add_row(Spinner('line', text=label, style=BLUE),
                     ProgressBar(total=total, completed=done, complete_style=GREEN, style='#314858'),
                     Text(f'{100*done//total:3}%', style=GREEN))
        return Panel(Group(steps(4 if stage == 2 else 3), Text(''), grid, Text(''), line),
                     title=f' File {index+1} / {count} ', border_style=BLUE)

    def live(self, path, index, count):
        return Live(self.view(path, index, count, 0), console=self.console,
                    refresh_per_second=8, transient=True)

    def result(self, path, index, count, output=None, error=None):
        color = RED if error is not None else GREEN
        label = 'ERROR' if error is not None else 'SAVED'
        detail = str(error)[:600] if error is not None else str(output)
        msg = Text(f'[{index+1}/{count} | {100*(index+1)//count}%] {label}  ', style='bold '+color)
        msg.append(f'{path.name} -> {detail}', style='default')
        self.console.print(msg)

    def finish(self, count, failed):
        color = RED if failed else GREEN
        self.console.print(Panel(Group(Text(f'100% processed  |  {count-failed} saved, {failed} failed.', style=color),
                                       ProgressBar(total=count, completed=count, finished_style=color)),
                                 title='Finished', border_style=color))
