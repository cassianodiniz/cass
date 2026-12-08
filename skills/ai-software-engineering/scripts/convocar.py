#!/usr/bin/env python3
"""convocar.py — parte MECÂNICA da convocação do conselho.

Dois modos:
  --catalogo [--dominio X]   imprime o catálogo compacto pro modelo escolher a mesa
  --mesa a,b,c               aplica as regras de quórum e emite a convocação auditável

O que este script NÃO faz: escolher os conselheiros. Casamento pergunta↔fonte é
julgamento semântico — grep erra onde o vocabulário se sobrepõe (~77% vs ~93%),
que é o caso normal entre fontes do mesmo domínio. O script prepara e valida;
o modelo decide.
"""
import argparse, json, sys, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def carregar(registro):
    if not registro.is_relative_to(ROOT):
        raise ValueError("O registro de fontes precisa estar dentro da biblioteca")
    caminhos = json.loads(registro.read_text(encoding='utf-8'))
    manifestos = {}
    for caminho in caminhos:
        arquivo = (registro.parent / caminho).resolve()
        if not arquivo.is_relative_to(ROOT):
            raise ValueError(f"Fonte fora da biblioteca: {caminho}")
        manifesto = json.loads(arquivo.read_text(encoding='utf-8'))
        pasta = arquivo.parent
        guia = (pasta / "GUIA.md").resolve()
        if not guia.is_relative_to(pasta) or not guia.is_file():
            raise ValueError(f'Fonte sem guia local em {arquivo}')
        slug = manifesto['skill']
        if slug in manifestos:
            raise ValueError(f'Fonte duplicada em {registro}: {slug}')
        manifestos[slug] = {**manifesto, '_guia': str(guia)}
    return manifestos


def cmd_catalogo(args, manifestos):
    catalogo = manifestos.values()
    ms = [m for m in catalogo if not args.dominio or args.dominio in m['dominio']]
    vocab = collections.Counter(d for m in catalogo for d in m['dominio'])

    print(f"# vocabulário de domínios ({len(vocab)} slugs)")
    print('  ' + ' · '.join(f'{k}({v})' for k, v in vocab.most_common()))
    print(f"\n# catálogo ({len(ms)} fontes{' em ' + args.dominio if args.dominio else ''})")
    for m in ms:
        f = m['fonte']
        print(f"\n## {m['skill']}  [{'·'.join(m['dominio'])}]")
        print(f"   {f.get('autor','?')} — {f.get('titulo','?')} ({m.get('knowledge_cutoff') or 'sem data'})"
              f"{' · verificável' if m.get('verificavel') else ''}")
        print(f"   Guia: {m['_guia']}")
        print(f"   COBRE: {'; '.join(m['intended_use'])}")
        print(f"   NÃO COBRE: {'; '.join(m['out_of_scope_uses'])}")
        if m.get('limitations'):
            print(f"   LIMITES: {'; '.join(m['limitations'])}")


def cmd_mesa(args, ms):
    escolhidos = list(dict.fromkeys(s.strip() for s in args.mesa.split(',') if s.strip()))
    faltando = [s for s in escolhidos if s not in ms]
    if faltando:
        print(f"[erro] fontes fora do catálogo desta área: {', '.join(faltando)}", file=sys.stderr)
        sys.exit(1)

    mesa = [ms[s] for s in escolhidos]
    n = len(mesa)

    # ---- quórum (contrato §8) ----
    if n == 0:
        print("QUÓRUM: VAZIO — nenhuma fonte do acervo cobre isso.")
        print("AÇÃO: responda que a estante não cobre a pergunta e PARE. "
              "Não convoque fonte fora do domínio para preencher silêncio.")
        sys.exit(0)
    if n == 1:
        print(f"QUÓRUM: CONSULTA (1 fonte) — não é conselho.")
        print(f"AÇÃO: consulte a fonte em {mesa[0]['_guia']} e informe que é uma consulta a uma fonte.")
        sys.exit(0)
    if n > 4:
        print(f"[aviso] {n} conselheiros — o contrato recomenda cortar em 4 e DECLARAR quem ficou de fora.",
              file=sys.stderr)

    # ---- sinais que a rodada 3 vai precisar ----
    datas = [m.get('knowledge_cutoff') for m in mesa]
    com_data = [d for d in datas if d]
    span = (min(com_data), max(com_data)) if com_data else None
    papeis = {(m.get('provenance') or {}).get('papel') for m in mesa}
    papeis.discard(None)

    print(f"# MESA ({n} conselheiros)")
    for m in mesa:
        f = m['fonte']
        tags = []
        if not m.get('verificavel'):
            tags.append('NÃO-VERIFICÁVEL')
        if not m.get('knowledge_cutoff'):
            tags.append('SEM DATA')
        print(f"  - {m['skill']}: {f.get('autor')} — {f.get('titulo')} "
              f"({m.get('knowledge_cutoff') or 's/data'}){' [' + ', '.join(tags) + ']' if tags else ''}")
        print(f"      Guia: {m['_guia']}")
        prov = m.get('provenance') or {}
        papel, modelo = prov.get('papel'), prov.get('modelo_de_negocio')
        if papel and papel != 'não determinado':
            print(f"      ângulo: {papel}")
            if modelo and modelo != 'não determinado':
                print(f"      ganha com: {modelo}")
            vies = prov.get('vies_declarado')
            if vies and vies != 'não determinado':
                print(f"      viés: {vies}")

    print("\n# SINAIS PARA A AGREGAÇÃO")
    if span and span[0][:4] != span[1][:4]:
        print(f"  ⚠ fontes de épocas diferentes ({span[0]} … {span[1]}) — "
              f"TIPAR CONFLITO (§7) antes de declarar divergência; maioria simples NÃO decide.")
    if sum(1 for d in datas if not d):
        print(f"  ⚠ {sum(1 for d in datas if not d)} fonte(s) sem data — não tipe conflito temporal com elas; declare a limitação.")
    if len(papeis) <= 1:
        print(f"  ⚠ provenance homogêneo ou ausente — concordância entre elas é SUSPEITA DE ECO, "
              f"não confirmação independente (§8.3).")
    nv = [m['skill'] for m in mesa if not m.get('verificavel')]
    if nv:
        print(f"  ⚠ sem fonte local para conferência: {', '.join(nv)} — afirmações entram marcadas e não desempatam sozinhas.")

    print(f"\n# ABERTURA AUDITÁVEL (§10) — inclua isto no verdict")
    nomes = ', '.join(f"{m['fonte'].get('autor')} ({m.get('knowledge_cutoff') or 's/data'})" for m in mesa)
    print(f"  Convocados: {nomes}")
    print("  Declare também quem ficou de fora e por qual campo.")


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--fontes', type=Path, default=ROOT / 'references/fontes.json', help='Registro local de fontes')
    mode = p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--catalogo', action='store_true')
    mode.add_argument('--mesa')
    p.add_argument('--dominio')
    a = p.parse_args()
    try:
        fontes = carregar(a.fontes.resolve())
    except (OSError, ValueError, KeyError, TypeError) as e:
        p.exit(1, f'[erro] catálogo inválido em {a.fontes}: {e}\n')
    if a.mesa is not None:
        cmd_mesa(a, fontes)
    else:
        cmd_catalogo(a, fontes)
