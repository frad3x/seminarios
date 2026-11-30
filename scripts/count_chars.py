"""Conta os caracteres (com espaços) do texto de cada caixa campotexto."""
import re
import sys
import glob

LIMITS = {"Resumo do projeto (em português)": 1000, "Abstract": 1000, "Visão a longo prazo": 3000,
          "Avanços científicos e tecnológicos": 5000, "Objetivos": 1000, "Interdisciplinaridade": 1000,
          "Impacto a longo prazo": 1000, "Potencial de inovação": 1000, "Comunicação e divulgação": 1000,
          "Plano de trabalhos e afetação de recursos": 1000, "Qualidade da equipa (e do consórcio)": 1000,
          "Título do projeto (em português)": 130, "Título do projeto (em inglês)": 130}


def plain(t):
    t = re.sub(r"%.*", "", t)
    t = re.sub(r"\\cite\{[^}]*\}", "[1]", t)
    t = re.sub(r"\\(ref|label)\{[^}]*\}", "1", t)
    t = re.sub(r"\\begin\{itemize\}(\[[^\]]*\])?|\\end\{itemize\}|\\item", " ", t)
    t = re.sub(r"\\(textbf|textit|emph)\{", "{", t)
    t = t.replace("~", " ").replace("\\,", " ").replace("\\%", "%").replace("\\&", "&")
    t = re.sub(r"[{}]", "", t)
    t = re.sub(r"\\[a-zA-Z]+", "", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t


for f in sorted(glob.glob(sys.argv[1] + "/sections/*.tex")):
    s = open(f, encoding="utf8").read()
    for m in re.finditer(r"\\subsection\{([^}]*)\}\s*\\begin\{campotexto\}(.*?)\\end\{campotexto\}", s, re.S):
        name, body = m.group(1), m.group(2)
        n = len(plain(body))
        lim = LIMITS.get(name)
        flag = "" if lim is None else ("OK" if n <= lim else f"EXCEDE ({lim})")
        print(f"{n:5d}  {flag:14s} {name}")
