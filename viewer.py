"""Optional desktop view of a fresh run. Requires PyQt5."""
import sys
from PyQt5.QtWidgets import QApplication,QWidget,QLabel,QGridLayout
from PyQt5.QtCore import Qt
from evaluate import evaluate, summarize, ROOT
app = QApplication(sys.argv)
widget = QWidget()
widget.setWindowTitle('Support agent evaluation')
widget.setStyleSheet('background: #ffffff')
grid = QGridLayout(widget)
grid.setContentsMargins(44,38,44,38)
grid.setSpacing(0)
def cell(row,col,text,width=1,size=25,bold=False,fg='#182840',bg='white',height=64):
    lab=QLabel(str(text))
    lab.setAlignment(Qt.AlignVCenter | (Qt.AlignLeft if col==0 else Qt.AlignCenter))
    lab.setStyleSheet(f'font: {"bold" if bold else "normal"} {size}px "DejaVu Sans"; color:{fg};background:{bg}; padding: 0 16px;')
    lab.setFixedHeight(height)
    grid.addWidget(lab,row,col,1,width)
rows=summarize(evaluate())
_,n,b,a=rows[-1]
cell(0,0,'support-agent-evals   /   evaluate.py',4,21,True,'#344F8C',height=44)
cell(1,0,'Support agent test results',4,43,True,height=84)
cell(2,0,f'{n} fictional cases     •     Rule-based demo     •     No API key',4,22,False,'#506079',height=58)
for j,name in enumerate(['Scenario','Cases','Before','After']):
    cell(3,j,name,1,24,True,'white','#17365D')
for i,(name,count,x,y) in enumerate(rows,4):
    total=name=='Total'
    for j,s in enumerate([name,count,f'{x}/{count}',f'{y}/{count}']):
        color='#182840'
        if j==3:color='#006748' if y==count or total else '#AD3521'
        cell(i,j,s,1,26,total or j==3,color,'#DCEBFF' if total else ('#F1F5F9' if i%2==0 else 'white'),68)
cell(i+1,0,f'Pass rate     {b/n:.0%}   →   {a/n:.0%}',4,34,True,'#164AC4',height=95)
cell(i+2,0,'Reconstructed test set. Rules and cases were developed together.',4,21,False,'#506079',height=42)
widget.setFixedWidth(1090)
widget.show()
app.processEvents()
if '--capture' in sys.argv:
    (ROOT/'results').mkdir(exist_ok=True)
    assert widget.grab().save(str(ROOT/'results'/'support-agent-results.png'))
else:
    sys.exit(app.exec_())
