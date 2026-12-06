"""Offline PPTX reading-order/formatting layer. Upstream MarkItDown is unmodified."""
import re
from collections import Counter
from decimal import Decimal
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE as ST, PP_PLACEHOLDER as PH
from markitdown.converters import PptxConverter


def text(s):
    return '\n\n'.join('  \n'.join(v.strip() for v in p.text.splitlines() if v.strip()) for p in s.text_frame.paragraphs if p.text.strip()) if s.has_text_frame else ''


def numbers(s):
    return [Decimal(x) for x in re.findall(r'\d+(?:\.\d+)?', s.replace('٫', '.'))]


def cell(s):
    return s.replace('|', r'\|').replace('\n', ' ')


def panel(group):
    # Recognize caption + (label, annotated value, miniature chart) repeated.
    # Only replace charts if the captions account for the plotted data.
    parts = [s for s in group.shapes if s.has_chart or text(s) or s.has_table or s.shape_type == ST.GROUP]
    if len(parts) < 7 or len(parts)%3 != 1 or not text(parts[0]): return None
    rows = []
    for a,b,c in zip(parts[1::3],parts[2::3],parts[3::3]):
        value = text(b)
        if not text(a) or not value or not c.has_chart: return None
        try:
            chart = c.chart
            cats = [str(x.label) for x in chart.plots[0].categories]
            series = list(chart.series)
            if len(chart.plots) != 1 or chart.has_title: return None
            if len(series)==1 and str(series[0].name)=='مقدار':
                vals = list(series[0].values)
                if len(vals)!=len(cats) or numbers(value)!=[d for k,v in zip(cats,vals) for d in (Decimal(k),Decimal(str(v)))]: return None
            elif [str(s.name) for s in series]==['از','پهنهٔ بازه'] and cats==[value]:
                lo,span = [Decimal(str(s.values[0])) for s in series]; ns=numbers(value)
                if ns!=[lo,lo+span]: return None
            else: return None
        except (AttributeError,ValueError,ArithmeticError,IndexError,TypeError): return None
        rows.append('| '+cell(text(a))+' | '+cell(value)+' |')
    return '**'+text(parts[0])+'**\n\n| مورد | مقدار |\n| --- | --- |\n'+'\n'.join(rows)


def clean_pptx(path):
    deck = Presentation(str(path)); conv = PptxConverter(); pages=[]; counts=Counter()
    for n,slide in enumerate(deck.slides,1):
        items=[]; title=slide.shapes.title
        def visit(shapes, grouped=False):
            ordered=sorted(shapes,key=lambda s:(s.top or 0,s.left or 0))
            # Numbered cards in parallel columns: keep each heading with its own body.
            markers=[s for s in ordered if re.fullmatch(r'0\d|۰\d',text(s))]
            cards={}; consumed=set()
            if len(markers)>=2 and len({s.top for s in markers})==1:
                for m in markers:
                    col=[s for s in ordered if s.left==m.left and s.width==m.width and s.top>m.top and text(s)]
                    if len(col)==2: cards[m.shape_id]=(int(text(m)),text(col[0]),text(col[1]),[s.shape_id for s in col])
                if len(cards)!=len(markers): cards={}
                for _,_,_,ids in cards.values(): consumed.update(ids)
            emitted=False
            for s in ordered:
                if s.shape_id in consumed: continue
                if s.shape_id in cards:
                    if not emitted:
                        for i,h,b,_ in sorted(cards.values()): items.append(('card',f'{i}. **{h}** — {b}',None))
                        emitted=True
                    continue
                if s.shape_type==ST.GROUP:
                    summary=panel(s)
                    if summary: items.append(('table',summary,None))
                    else: visit(s.shapes,True)
                    continue
                if s.is_placeholder and s.placeholder_format.type in (PH.FOOTER,PH.HEADER,PH.DATE,PH.SLIDE_NUMBER): continue
                if conv._is_picture(s): continue
                if s.has_table: items.append(('table',conv._convert_table_to_markdown(s.table).strip(),None)); continue
                if s.has_chart:
                    md=conv._convert_chart_to_markdown(s.chart).strip()
                    if md.startswith('### Chart\n') and not s.chart.has_title:
                        md=md.replace('### Chart\n','**داده‌های نمودار**\n',1)
                    md=md.replace('\n| Category |','\n| دسته |',1)
                    items.append(('sidechart' if grouped else 'chart',md,None)); continue
                t=text(s)
                if not t: continue
                r='side' if grouped else 'text'; k=None
                if not grouped:
                    y=(s.top or 0)/deck.slide_height
                    if title is not None and s.shape_id==title.shape_id: r='title'
                    elif y>=.85 and len(t)<=80:
                        if t.isdecimal() and int(t)==n and s.width<deck.slide_width*.06: continue
                        r='foot'; k=(r,t,round(y,1))
                    elif y<.18 and len(t)<=100 and '\n' not in t:
                        r='head'; k=(r,t,round(y,1))
                items.append((r,t,k))
        visit(slide.shapes); counts.update({k for _,_,k in items if k}); pages.append(items)
    output=[]; previous=set()
    for n,items in enumerate(pages,1):
        blocks=['## اسلاید '+str(n).translate(str.maketrans('0123456789','۰۱۲۳۴۵۶۷۸۹'))]; seen=set(); current=set()
        # Prefer main content over matching sidebar labels.
        main={t for r,t,_ in items if r in ('text','head','title')}; main.update(m.group(1) for r,t,_ in items if r=='card' and (m:=re.search(r'\*\*(.*?)\*\*',t)))
        for r,t,k in sorted(items,key=lambda x:(x[0]!='title',x[0] in ('side','sidechart'))):
            if r=='foot' and counts[k]>=3: continue
            if r=='head':
                current.add(k)
                if k in previous: continue
            if r=='side' and t in main: continue
            if r not in ('table','chart','sidechart','card'):
                if t in seen and not t.isdecimal(): continue
                seen.add(t)
            blocks.append(('### ' if r in ('title','head') else '')+t)
        previous=current; output.append('\n\n'.join(blocks))
    return '\n\n'.join(output)+'\n'
