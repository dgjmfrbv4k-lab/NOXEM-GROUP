"""Format court, texte simple, sans image (style email personnel 1-à-1)."""
import json, sys, html
T = {
 'en': dict(subj='Glass supply for {co}', hi='Hello,',
   p1="I'm Aaron Harfi from NOXEM GROUP in Lyon, France. We ship flat glass by full container to {port}: clear float, tempered, laminated, mirror and insulated units, cut to size if needed.",
   p2="Payment can be on delivery or at 30 days, with no deposit, subject to our credit insurer's approval.",
   q="Who handles glass purchasing at {co}? If it is you, which thicknesses and sizes do you buy most? I will send you our price CIF {port}.",
   bye='Best regards,', pres='President', off="If this is not relevant for you, just reply \"no\" and I won't write again."),
 'es': dict(subj='Vidrio para {co}', hi='Buenos días,',
   p1="Soy Aaron Harfi, de NOXEM GROUP en Lyon, Francia. Enviamos vidrio plano por contenedor completo hasta {port}: float claro, templado, laminado, espejo y vidrio insulado, cortado a medida si lo necesita.",
   p2="El pago puede ser a la entrega o a 30 días, sin anticipo, sujeto a la aprobación de nuestra aseguradora de crédito.",
   q="¿Quién se encarga de las compras de vidrio en {co}? Si es usted, ¿qué espesores y medidas compra más? Le enviaré nuestro precio CIF {port}.",
   bye='Saludos cordiales,', pres='Presidente', off="Si no le interesa, responda simplemente \"no\" y no le volveré a escribir."),
 'pt': dict(subj='Vidro para {co}', hi='Bom dia,',
   p1="Sou Aaron Harfi, da NOXEM GROUP em Lyon, França. Enviamos vidro plano por contêiner completo até {port}: float incolor, temperado, laminado, espelho e vidro insulado, cortado sob medida se necessário.",
   p2="O pagamento pode ser na entrega ou em 30 dias, sem entrada, sujeito à aprovação da nossa seguradora de crédito.",
   q="Quem cuida das compras de vidro na {co}? Se for você, quais espessuras e medidas vocês compram mais? Envio o nosso preço CIF {port}.",
   bye='Atenciosamente,', pres='Presidente', off="Se não for do seu interesse, basta responder \"não\" e não voltarei a escrever."),
 'fr': dict(subj='Verre pour {co}', hi='Bonjour,',
   p1="Je suis Aaron Harfi, de NOXEM GROUP à Lyon. Nous livrons du verre plat par conteneur complet jusqu'à {port} : float clair, trempé, feuilleté, miroir et double vitrage, coupé sur mesure si besoin.",
   p2="Le paiement peut se faire à la livraison ou à 30 jours, sans acompte, sous réserve de l'accord de notre assureur-crédit.",
   q="Qui s'occupe des achats de verre chez {co} ? Si c'est vous, quelles épaisseurs et quels formats achetez-vous le plus ? Je vous envoie notre prix CIF {port}.",
   bye='Cordialement,', pres='Président', off="Si ce n'est pas pour vous, répondez simplement « non » et je ne vous écrirai plus."),
}
def build(c):
    l = c.get('lang') if c.get('lang') in T else 'en'
    t = T[l]; co = c['company'].strip(); port = c['port'].strip()
    paras = [t['hi'], t['p1'].format(port=port), t['p2'], t['q'].format(co=co, port=port)]
    sig = [t['bye'], 'Aaron Harfi', f"{t['pres']} – NOXEM GROUP SAS, Lyon", 'WhatsApp +33 6 86 13 12 71', 'noxemgroup.com']
    body = '\n\n'.join(paras) + '\n\n' + '\n'.join(sig) + '\n\n' + t['off']
    e = lambda s: html.escape(s, quote=False)
    hb = ''.join(f'<p>{e(p)}</p>' for p in paras) + '<p>' + '<br>'.join(e(s) for s in sig) + '</p>' + f'<p style="color:#888;font-size:12px">{e(t["off"])}</p>'
    return {'to': c['email'], 'company': co, 'zone': c.get('zone'), 'subject': t['subj'].format(co=co), 'body': body, 'htmlBody': hb, 'attachments': []}
if __name__ == '__main__':
    q = [build(c) for c in json.load(open(sys.argv[2]))]
    json.dump(q, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1); print(len(q), 'emails (texte court)')
