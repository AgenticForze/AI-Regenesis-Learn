"""Tiny notebook builder: nb(title, cells) where cells are ('md'|'code', text)."""
import nbformat as nbf, sys, os
from nbclient import NotebookClient
def build(path, cells, run=True, kernel='python3'):
    nb = nbf.v4.new_notebook()
    nb.metadata = {"kernelspec": {"name": "python3", "display_name": "Python 3"}, "language_info": {"name": "python"}, "colab": {"provenance": []}}
    for kind, text in cells:
        text = text.strip("\n")
        nb.cells.append(nbf.v4.new_markdown_cell(text) if kind == 'md' else nbf.v4.new_code_cell(text))
    if run:
        NotebookClient(nb, timeout=300, kernel_name=kernel, resources={'metadata': {'path': os.path.dirname(path)}}).execute()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    nbf.write(nb, path)
    outs = []
    for c in nb.cells:
        if c.cell_type == 'code':
            for o in c.get('outputs', []):
                if o.get('output_type') == 'stream': outs.append(o['text'])
                elif 'data' in o and 'text/plain' in o['data'] and 'image/png' not in o['data']: outs.append(o['data']['text/plain'])
                elif o.get('output_type') == 'error': outs.append('ERROR ' + o['ename'] + ': ' + o['evalue'])
    print(f"== {os.path.basename(path)}\n" + "\n".join(outs))
