#!/usr/bin/env python3
"""Builds index.html (DE) and en/index.html (EN) from one template. Run: python3 build.py"""
import os, html
ROOT = os.path.dirname(os.path.abspath(__file__))

ICONS = {
 "tap": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v6M8 9h8M6 9a3 3 0 0 0-3 3v2h18v-2a3 3 0 0 0-3-3M9 14v2a3 3 0 0 0 6 0v-2M17 17c0 1.5 1.5 3 1.5 3s1.5-1.5 1.5-3-1.5-2-1.5-2-1.5.5-1.5 2z"/></svg>',
 "pipe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7h6a4 4 0 0 1 4 4v10M3 4v6M21 7h-4M17 4v6M13 21h4"/></svg>',
 "scan": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3"/></svg>',
 "drop": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/></svg>',
 "tools": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a4 4 0 0 0 5 5L22 9l-2-2-1.3 1.3-3-3L17 4l-2-2-2.7 2.3a4 4 0 0 0 2.4 2zM3 21l8-8"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8.1 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.8 2z"/></svg>',
 "wa": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1.1 2.7c.1.2 1.8 2.8 4.5 3.9 1.7.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.5-.3z"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s7-7 7-12a7 7 0 1 0-14 0c0 5 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2 4 5v6c0 5 3.5 9.5 8 11 4.5-1.5 8-6 8-11V5z"/><path d="m9 12 2 2 4-4"/></svg>',
 "euro": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6a7 7 0 0 0-11 2M18 18a7 7 0 0 1-11-2M4 10h10M4 14h10"/></svg>',
 "star": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 2 3 6.5 7 1-5 5 1.2 7L12 18l-6.2 3.5L7 14.5l-5-5 7-1z"/></svg>',
}

LOGO = '''<svg viewBox="0 0 64 64" fill="none"><path d="M32 4 56 18v28L32 60 8 46V18z" stroke="#c9ced6" stroke-width="4" stroke-linejoin="round"/><path d="M32 4 56 18v8" stroke="#ff7a00" stroke-width="4" stroke-linecap="round"/><path d="M24 44V22h11a7 7 0 0 1 0 14h-6l9 8" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M20 30s-4 4-4 7a4 4 0 0 0 8 0c0-3-4-7-4-7z" fill="#2aa7ff"/></svg>'''

MAP = '''<svg viewBox="0 0 400 520" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{maplabel}">
<defs><linearGradient id="g" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#1b232e"/><stop offset="1" stop-color="#0f141b"/></linearGradient></defs>
<path d="M200 20 235 30 245 70 270 75 290 60 330 70 345 100 355 140 350 200 330 230 300 260 290 300 305 330 330 360 335 400 300 430 270 460 230 470 210 490 170 480 140 440 120 400 110 370 90 340 80 300 70 250 95 200 90 160 130 150 150 120 170 100 175 60 190 40Z" fill="url(#g)" stroke="#2a3443" stroke-width="2"/>
<g font-family="Barlow Condensed, Arial Narrow, sans-serif" font-weight="700" font-size="15" fill="#fff" text-anchor="middle">
<g><circle cx="205" cy="62" r="9" fill="#ff7a00"/><circle cx="205" cy="62" r="18" fill="#ff7a00" opacity=".25"><animate attributeName="r" values="12;24;12" dur="2.4s" repeatCount="indefinite"/></circle><text x="205" y="40">Schleswig-Holstein</text></g>
<g><circle cx="160" cy="135" r="9" fill="#ff7a00"/><circle cx="160" cy="135" r="18" fill="#ff7a00" opacity=".25"><animate attributeName="r" values="12;24;12" dur="2.4s" begin=".4s" repeatCount="indefinite"/></circle><text x="128" y="128">Bremen</text></g>
<g><circle cx="205" cy="185" r="9" fill="#ff7a00"/><circle cx="205" cy="185" r="18" fill="#ff7a00" opacity=".25"><animate attributeName="r" values="12;24;12" dur="2.4s" begin=".8s" repeatCount="indefinite"/></circle><text x="235" y="215">Niedersachsen</text></g>
<g><circle cx="110" cy="265" r="9" fill="#ff7a00"/><circle cx="110" cy="265" r="18" fill="#ff7a00" opacity=".25"><animate attributeName="r" values="12;24;12" dur="2.4s" begin="1.2s" repeatCount="indefinite"/></circle><text x="140" y="295">Nordrhein-Westfalen</text></g>
<g><circle cx="175" cy="435" r="9" fill="#ff7a00"/><circle cx="175" cy="435" r="18" fill="#ff7a00" opacity=".25"><animate attributeName="r" values="12;24;12" dur="2.4s" begin="1.6s" repeatCount="indefinite"/></circle><text x="215" y="465">Baden-Württemberg</text></g>
</g></svg>'''

STATES = [("Schleswig-Holstein","Kiel, Lübeck, Flensburg"),("Bremen","Bremen, Bremerhaven"),("Niedersachsen","Hannover, Braunschweig, Oldenburg, Osnabrück"),("Nordrhein-Westfalen","Köln, Düsseldorf, Dortmund, Essen, Münster"),("Baden-Württemberg","Stuttgart, Karlsruhe, Mannheim, Freiburg")]

T = {
"de": dict(
  lang="de", other="en", other_href="en/", self_href="./", css="assets/", title="ROHRWERK – Sanitär, Rohrtechnik & Leckortung | 24/7 Notdienst",
  desc="ROHRWERK: Sanitärinstallation, Rohrtechnik, Leckortung, Rohrreinigung und Wartung. 24/7 Notdienst in Niedersachsen, NRW, Schleswig-Holstein, Bremen und Baden-Württemberg.",
  top_left="24/7 Notdienst – auch an Wochenenden & Feiertagen", top_right="Jetzt anrufen:",
  nav=[("#leistungen","Leistungen"),("#warum","Warum wir"),("#gebiet","Einsatzgebiet"),("#ueber","Über uns"),("#faq","FAQ"),("#kontakt","Kontakt")],
  nav_cta="Notdienst anrufen",
  h1='Rohrbruch? Verstopfung? <span class="accent">Wir sind in 60 Minuten da.</span>',
  lead="Sanitär, Rohrtechnik und Leckortung vom Meisterbetrieb. Schnell, sauber, zum Festpreis – rund um die Uhr in Ihrer Region.",
  cta1="Jetzt Notdienst rufen", cta2="Leistungen ansehen", badge="Notdienst",
  trust=[("clock","Schnelle Anfahrt in 30–60 Min."),("euro","Transparente Festpreise"),("shield","Meisterbetrieb mit Garantie"),("star","Über 1.000 zufriedene Kunden")],
  eyebrow=dict(s="Was wir tun",w="Ihre Vorteile",p="Ablauf",a="Wo wir sind",ab="Der Betrieb",t="Bewertungen",f="Gut zu wissen",c="Kontakt"),
  s_h='Unsere <span>Leistungen</span>', s_sub="Vom tropfenden Wasserhahn bis zur kompletten Badsanierung – ein Ansprechpartner für alles rund um Wasser und Rohr.",
  services=[
   ("sanitaer","tap","Sanitärinstallation","Montage und Austausch von Armaturen, WCs, Duschen und Waschbecken. Komplette Badsanierung aus einer Hand – sauber und termingerecht."),
   ("rohrtechnik","pipe","Rohrtechnik","Neuverlegung, Reparatur und Sanierung von Trinkwasser-, Abwasser- und Heizungsleitungen. Moderne Pressfitting-Technik, dauerhaft dicht."),
   ("leckortung","scan","Leckortung","Zerstörungsfreie Ortung versteckter Wasserschäden mit Thermografie, Akustik und Feuchtemessung. Punktgenau statt aufstemmen."),
   ("rohrreinigung","drop","Rohrreinigung","Verstopfte Abflüsse, Toiletten und Fallrohre lösen wir mit Spiralmaschine und Hochdruckspülung – rückstandsfrei und ohne Chemie."),
   ("wartung","tools","Wartung & Service","Regelmäßige Inspektion von Leitungen, Armaturen und Anlagen. Wartungsverträge für Hausverwaltungen, Vermieter und Gewerbe."),
  ],
  w_h='Warum <span>ROHRWERK</span>?', w_sub="Weil Sie bei einem Wasserschaden keine Zeit für Experimente haben.",
  why=[("24/7","Immer erreichbar","Notdienst an 365 Tagen – nachts, am Wochenende und an Feiertagen. Ein Anruf genügt."),("60","Minuten Reaktionszeit","Unsere Monteure sind regional stationiert und meist innerhalb einer Stunde vor Ort."),("0 €","Versteckte Kosten","Festpreis vor Arbeitsbeginn. Keine Überraschungen auf der Rechnung – versprochen."),("100 %","Meisterqualität","Zertifizierte Fachkräfte, Markenmaterial und Gewährleistung auf alle Arbeiten.")],
  p_h='So <span>funktioniert’s</span>', p_sub="In vier Schritten vom Problem zur Lösung.",
  steps=[("Anrufen","Schildern Sie uns kurz Ihr Problem – telefonisch oder über das Formular."),("Festpreis erhalten","Sie bekommen vorab eine klare Kosteneinschätzung."),("Monteur kommt","Unser Fachmann ist schnell vor Ort und löst das Problem."),("Fertig & sauber","Wir hinterlassen alles sauber und dokumentieren die Arbeit.")],
  a_h='Unser <span>Einsatzgebiet</span>', a_sub="Fünf Bundesländer, ein Standard: schnell, zuverlässig, fair.",
  area_note="Ihr Ort ist nicht dabei? Rufen Sie uns an – wir finden eine Lösung.", maplabel="Karte des Einsatzgebiets",
  e_h="Wasserschaden? Jetzt handeln!", e_p="Jede Minute zählt. Unser Notdienst ist rund um die Uhr für Sie erreichbar – ohne Aufpreis für den Anruf.",
  ab_h='Über <span>uns</span>', ab_p1="ROHRWERK ist ein inhabergeführter Fachbetrieb für Sanitär- und Rohrtechnik. Was als kleiner Handwerksbetrieb begann, ist heute ein Team erfahrener Monteure, das in fünf Bundesländern im Einsatz ist.",
  ab_p2="Wir glauben an ehrliche Arbeit: faire Preise, saubere Ausführung und Technik, die hält. Deshalb empfehlen uns Hausverwaltungen, Vermieter und Privatkunden seit Jahren weiter.",
  ab_list=["Meisterbetrieb, eingetragen in der Handwerksrolle","Festangestellte Monteure – keine Subunternehmer","Modernste Ortungs- und Reinigungstechnik","Rechnung mit Gewährleistung, keine Barzahlung nötig"],
  t_h='Das sagen unsere <span>Kunden</span>',
  quotes=[("Rohrbruch um 2 Uhr nachts – nach 45 Minuten war der Monteur da und hat alles sauber repariert. Preis wie am Telefon besprochen.","Familie K., Hannover"),("Die Leckortung hat uns das Aufstemmen des ganzen Bades erspart. Absolut professionell.","Hausverwaltung M., Köln"),("Schnell, freundlich, pünktlich. Unser Abfluss läuft wieder wie neu. Klare Empfehlung!","S. Brandt, Bremen")],
  f_h='Häufige <span>Fragen</span>',
  faq=[("Was kostet der Notdienst?","Der Anruf ist kostenlos. Vor Arbeitsbeginn nennen wir Ihnen einen Festpreis inklusive Anfahrt – Sie entscheiden dann in Ruhe."),("Wie schnell sind Sie vor Ort?","Im Notfall in der Regel innerhalb von 30 bis 60 Minuten, abhängig von Ihrem Standort und der aktuellen Auslastung."),("Arbeiten Sie auch für Hausverwaltungen und Gewerbe?","Ja. Wir bieten Rahmen- und Wartungsverträge mit festen Ansprechpartnern und priorisierter Notdienst-Reaktion."),("Übernimmt die Versicherung die Leckortung?","In den meisten Fällen ja. Wir erstellen eine detaillierte Dokumentation, die Sie direkt bei Ihrer Versicherung einreichen können.")],
  c_h='Kontakt <span>aufnehmen</span>', c_sub="Rufen Sie an oder schreiben Sie uns – wir melden uns schnellstmöglich zurück.",
  c_phone="Telefon (24/7)", c_wa="WhatsApp", wa_msg="Hallo ROHRWERK, ich brauche Hilfe bei: ", wa_btn="WhatsApp schreiben", c_mail="E-Mail", c_addr="Adresse", c_hours="Bürozeiten", c_hours_v="Mo–Fr 7:00–18:00 · Notdienst rund um die Uhr",
  f_name="Name", f_phone="Telefon", f_email="E-Mail", f_service="Leistung", f_services=["Notdienst","Sanitärinstallation","Rohrtechnik","Leckortung","Rohrreinigung","Wartung & Service","Sonstiges"],
  f_msg="Ihre Nachricht", f_check="Ich habe die Datenschutzerklärung gelesen und stimme der Verarbeitung meiner Daten zur Bearbeitung meiner Anfrage zu.", f_btn="Anfrage senden", f_ok="Vielen Dank! Wir melden uns schnellstmöglich.",
  ft_about="Ihr Fachbetrieb für Sanitär, Rohrtechnik und Leckortung mit 24/7 Notdienst in Norddeutschland und Baden-Württemberg.",
  ft_services="Leistungen", ft_area="Einsatzgebiet", ft_legal="Rechtliches", legal=[("impressum.html","Impressum"),("datenschutz.html","Datenschutz")],
  copy="Alle Rechte vorbehalten.",
),
"en": dict(
  lang="en", other="de", other_href="../", self_href="./", css="../assets/", title="ROHRWERK – Plumbing, Pipe Technology & Leak Detection | 24/7 Emergency Service",
  desc="ROHRWERK: plumbing installation, pipe technology, leak detection, drain cleaning and maintenance. 24/7 emergency service in Lower Saxony, NRW, Schleswig-Holstein, Bremen and Baden-Württemberg.",
  top_left="24/7 emergency service – weekends & holidays included", top_right="Call now:",
  nav=[("#leistungen","Services"),("#warum","Why us"),("#gebiet","Service area"),("#ueber","About"),("#faq","FAQ"),("#kontakt","Contact")],
  nav_cta="Call emergency line",
  h1='Burst pipe? Blocked drain? <span class="accent">We’re there within 60 minutes.</span>',
  lead="Plumbing, pipe technology and leak detection from a certified master craftsman business. Fast, clean, fixed prices – around the clock in your region.",
  cta1="Call emergency service", cta2="View services", badge="Emergency",
  trust=[("clock","On site in 30–60 min."),("euro","Transparent fixed prices"),("shield","Certified master business with warranty"),("star","Over 1,000 happy customers")],
  eyebrow=dict(s="What we do",w="Your benefits",p="Process",a="Where we are",ab="The company",t="Reviews",f="Good to know",c="Contact"),
  s_h='Our <span>Services</span>', s_sub="From a dripping tap to a full bathroom renovation – one partner for everything water and pipes.",
  services=[
   ("sanitaer","tap","Plumbing Installation","Fitting and replacing taps, toilets, showers and basins. Complete bathroom renovations from a single source – clean and on schedule."),
   ("rohrtechnik","pipe","Pipe Technology","New installation, repair and renovation of drinking water, waste water and heating pipes. Modern press-fitting technology, permanently sealed."),
   ("leckortung","scan","Leak Detection","Non-destructive location of hidden water damage using thermal imaging, acoustics and moisture measurement. Pinpoint accuracy instead of breaking walls."),
   ("rohrreinigung","drop","Drain Cleaning","Blocked drains, toilets and downpipes cleared with spiral machines and high-pressure flushing – residue-free and without chemicals."),
   ("wartung","tools","Maintenance & Service","Regular inspection of pipes, fittings and systems. Maintenance contracts for property managers, landlords and businesses."),
  ],
  w_h='Why <span>ROHRWERK</span>?', w_sub="Because when water is leaking, there is no time for experiments.",
  why=[("24/7","Always reachable","Emergency service 365 days a year – nights, weekends and holidays. One call is all it takes."),("60","Minute response time","Our technicians are stationed regionally and usually on site within an hour."),("0 €","Hidden costs","Fixed price before work begins. No surprises on the invoice – guaranteed."),("100 %","Master quality","Certified specialists, brand-name materials and warranty on all work.")],
  p_h='How it <span>works</span>', p_sub="From problem to solution in four steps.",
  steps=[("Call us","Briefly describe your problem – by phone or via the form."),("Get a fixed price","You receive a clear cost estimate in advance."),("Technician arrives","Our specialist is on site quickly and solves the problem."),("Done & clean","We leave everything clean and document the work.")],
  a_h='Our <span>Service Area</span>', a_sub="Five federal states, one standard: fast, reliable, fair.",
  area_note="Your town not listed? Give us a call – we’ll find a solution.", maplabel="Map of the service area",
  e_h="Water damage? Act now!", e_p="Every minute counts. Our emergency line is available around the clock – no extra charge for calling.",
  ab_h='About <span>us</span>', ab_p1="ROHRWERK is an owner-managed specialist company for plumbing and pipe technology. What began as a small craft business is now a team of experienced technicians operating across five federal states.",
  ab_p2="We believe in honest work: fair prices, clean execution and technology that lasts. That is why property managers, landlords and private customers have recommended us for years.",
  ab_list=["Certified master business, registered in the trade register","Permanently employed technicians – no subcontractors","State-of-the-art detection and cleaning equipment","Invoice with warranty, no cash payment required"],
  t_h='What our <span>customers</span> say',
  quotes=[("Burst pipe at 2 a.m. – the technician arrived after 45 minutes and fixed everything cleanly. Price exactly as discussed on the phone.","Family K., Hanover"),("The leak detection saved us from tearing open the whole bathroom. Absolutely professional.","Property management M., Cologne"),("Fast, friendly, punctual. Our drain runs like new again. Highly recommended!","S. Brandt, Bremen")],
  f_h='Frequently asked <span>questions</span>',
  faq=[("What does the emergency service cost?","The call is free. Before work begins we quote a fixed price including travel – then you decide at your leisure."),("How quickly can you be on site?","In an emergency usually within 30 to 60 minutes, depending on your location and current workload."),("Do you also work for property managers and businesses?","Yes. We offer framework and maintenance contracts with dedicated contacts and prioritised emergency response."),("Does insurance cover leak detection?","In most cases, yes. We provide detailed documentation that you can submit directly to your insurer.")],
  c_h='Get in <span>touch</span>', c_sub="Call us or send a message – we will get back to you as soon as possible.",
  c_phone="Phone (24/7)", c_wa="WhatsApp", wa_msg="Hello ROHRWERK, I need help with: ", wa_btn="Message on WhatsApp", c_mail="Email", c_addr="Address", c_hours="Office hours", c_hours_v="Mon–Fri 7:00–18:00 · Emergency service around the clock",
  f_name="Name", f_phone="Phone", f_email="Email", f_service="Service", f_services=["Emergency","Plumbing installation","Pipe technology","Leak detection","Drain cleaning","Maintenance & service","Other"],
  f_msg="Your message", f_check="I have read the privacy policy and agree to the processing of my data to handle my request.", f_btn="Send request", f_ok="Thank you! We will get back to you shortly.",
  ft_about="Your specialist for plumbing, pipe technology and leak detection with 24/7 emergency service in Northern Germany and Baden-Württemberg.",
  ft_services="Services", ft_area="Service area", ft_legal="Legal", legal=[("imprint.html","Imprint"),("privacy.html","Privacy")],
  copy="All rights reserved.",
),
}

# Company data – placeholders from the business card; replace with real data
CO = dict(name="ROHRWERK", phone="+49 160 7758082", phone_href="tel:+491607758082", wa="+49 160 7758082", wa_href="https://wa.me/491607758082?text=", email="info@rohrwerk.de", street="Musterstraße 12", city="12345 Musterstadt")

def page(t):
    nav = "".join(f'<li><a href="{h}">{html.escape(l)}</a></li>' for h,l in t["nav"])
    trust = "".join(f'<div>{ICONS[i]}<span>{html.escape(x)}</span></div>' for i,x in t["trust"])
    services = "".join(f'''<article class="card reveal"><div class="ico">{ICONS[ic]}</div><img src="{t["css"]}img/{img}.jpg" alt="{html.escape(h)}" loading="lazy"><div class="body"><h3>{html.escape(h)}</h3><p>{html.escape(p)}</p></div></article>''' for img,ic,h,p in t["services"])
    why = "".join(f'<div class="why-item reveal"><div class="num">{n}</div><h3>{html.escape(h)}</h3><p>{html.escape(p)}</p></div>' for n,h,p in t["why"])
    steps = "".join(f'<div class="step reveal"><h3>{html.escape(h)}</h3><p>{html.escape(p)}</p></div>' for h,p in t["steps"])
    states = "".join(f'<li><span class="dot"></span>{s}<small>{c}</small></li>' for s,c in STATES)
    quotes = "".join(f'<div class="quote reveal"><div class="stars">★★★★★</div><p>„{html.escape(q)}“</p><footer>— {html.escape(a)}</footer></div>' for q,a in t["quotes"])
    faq = "".join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q,a in t["faq"])
    opts = "".join(f'<option>{html.escape(o)}</option>' for o in t["f_services"])
    ft_services = "".join(f'<li><a href="#leistungen">{html.escape(h)}</a></li>' for _,_,h,_ in t["services"])
    ft_area = "".join(f'<li>{s}</li>' for s,_ in STATES)
    legal = "".join(f'<li><a href="{h}">{l}</a></li>' for h,l in t["legal"])
    legal_inline = " · ".join(f'<a href="{h}">{l}</a>' for h,l in t["legal"])
    de_href = "./" if t["lang"]=="de" else "../"
    en_href = "en/" if t["lang"]=="de" else "./"
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]}</title>
<meta name="claude:search" content="Preview of a bilingual German and English website for a plumbing company offering plumbing installation, pipe technology, leak detection, drain cleaning and maintenance with a 24/7 emergency service. Dark theme with orange accents, hero image, service cards, service-area map, FAQ and contact form. Landing page, business website, Handwerker Website.">
<meta name="description" content="{t["desc"]}">
<link rel="alternate" hreflang="de" href="https://rohrwerk-notdienst.de/">
<link rel="alternate" hreflang="en" href="https://rohrwerk-notdienst.de/en/">
<link rel="alternate" hreflang="x-default" href="https://rohrwerk-notdienst.de/">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{t["css"]}style.css">
<script>document.documentElement.classList.add("js")</script>
<link rel="icon" href="data:image/svg+xml,{LOGO.replace('#','%23').replace('"',"'")}">
<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Plumber","name":"{CO["name"]}","telephone":"{CO["phone"]}","email":"{CO["email"]}","address":{{"@type":"PostalAddress","streetAddress":"{CO["street"]}","addressLocality":"{CO["city"].split(' ',1)[1]}","postalCode":"{CO["city"].split(' ')[0]}","addressCountry":"DE"}},"areaServed":[{",".join('{"@type":"State","name":"%s"}'%s for s,_ in STATES)}],"contactPoint":{{"@type":"ContactPoint","telephone":"{CO["wa"]}","contactType":"customer service","contactOption":"TollFree","availableLanguage":["German","English"]}},"openingHours":"Mo-Su 00:00-24:00","priceRange":"€€"}}
</script>
</head>
<body>
<div class="topbar"><div class="container"><span class="tb-left">⏱ {t["top_left"]}</span><span class="tb-right"><span class="tb-label">{t["top_right"]}</span> <a href="{CO["phone_href"]}" class="tb-phone">{ICONS["phone"]} <strong>{CO["phone"]}</strong></a> <span class="sep">·</span> <a href="{CO["wa_href"]}{t["wa_msg"]}" target="_blank" rel="noopener" class="wa-top">{ICONS["wa"]} <strong>{CO["wa"]}</strong></a></span></div></div>
<header><div class="container"><nav>
<a class="logo" href="{t["self_href"]}">{LOGO}<span>ROHR<b>WERK</b></span></a>
<ul class="menu" id="menu">{nav}</ul>
<div class="nav-cta">
<div class="lang"><a href="{de_href}" class="{'active' if t['lang']=='de' else ''}">DE</a><a href="{en_href}" class="{'active' if t['lang']=='en' else ''}">EN</a></div>
<a class="btn btn-primary" href="{CO["phone_href"]}">{ICONS["phone"]} {t["nav_cta"]}</a>
<button class="burger" id="burger" aria-label="Menu">☰</button>
</div></nav></div></header>

<section class="hero" id="top">
<div class="hero-bg"></div><div class="hero-water"></div>
<div class="container">
<div class="badge247"><span class="big">24/7</span><span class="small">{t["badge"]}</span></div>
<h1>{t["h1"]}</h1>
<p class="lead">{t["lead"]}</p>
<div class="hero-actions"><a class="btn btn-primary" href="{CO["phone_href"]}">{ICONS["phone"]} {t["cta1"]}</a><a class="btn btn-wa" href="{CO["wa_href"]}{t["wa_msg"]}" target="_blank" rel="noopener">{ICONS["wa"]} {t["wa_btn"]}</a><a class="btn btn-ghost" href="#leistungen">{t["cta2"]}</a></div>
</div></section>
<div class="stripe"></div>
<div class="trust"><div class="container">{trust}</div></div>

<section id="leistungen"><div class="container">
<p class="eyebrow">{t["eyebrow"]["s"]}</p><h2>{t["s_h"]}</h2><p class="sub">{t["s_sub"]}</p>
<div class="services-grid">{services}</div>
</div></section>

<section class="why" id="warum"><div class="container">
<p class="eyebrow">{t["eyebrow"]["w"]}</p><h2>{t["w_h"]}</h2><p class="sub">{t["w_sub"]}</p>
<div class="why-grid">{why}</div>
</div></section>

<section id="ablauf"><div class="container">
<p class="eyebrow">{t["eyebrow"]["p"]}</p><h2>{t["p_h"]}</h2><p class="sub">{t["p_sub"]}</p>
<div class="steps">{steps}</div>
</div></section>

<section class="area" id="gebiet"><div class="container">
<p class="eyebrow">{t["eyebrow"]["a"]}</p><h2>{t["a_h"]}</h2><p class="sub">{t["a_sub"]}</p>
<div class="area-grid">
<div><ul class="states">{states}</ul><p class="sub" style="margin-top:1.2rem">{t["area_note"]}</p></div>
<div class="map">{MAP.format(maplabel=t["maplabel"])}</div>
</div></div></section>

<section class="emergency"><div class="container">
<div><h2>{t["e_h"]}</h2><p>{t["e_p"]}</p></div>
<div class="em-actions"><a class="btn" href="{CO["phone_href"]}">{ICONS["phone"]} {CO["phone"]}</a><a class="btn btn-wa" href="{CO["wa_href"]}{t["wa_msg"]}" target="_blank" rel="noopener">{ICONS["wa"]} WhatsApp</a></div>
</div></section>

<section class="about" id="ueber"><div class="container"><div class="about-grid">
<img src="{t["css"]}img/wartung.jpg" alt="ROHRWERK Team" loading="lazy">
<div><p class="eyebrow">{t["eyebrow"]["ab"]}</p><h2>{t["ab_h"]}</h2><p>{t["ab_p1"]}</p><p style="margin-top:.8rem">{t["ab_p2"]}</p>
<ul>{"".join(f"<li>{html.escape(x)}</li>" for x in t["ab_list"])}</ul></div>
</div></div></section>

<section class="why"><div class="container">
<p class="eyebrow">{t["eyebrow"]["t"]}</p><h2>{t["t_h"]}</h2>
<div class="quotes">{quotes}</div>
</div></section>

<section id="faq"><div class="container">
<p class="eyebrow">{t["eyebrow"]["f"]}</p><h2>{t["f_h"]}</h2>
<div style="max-width:820px">{faq}</div>
</div></section>

<section class="contact" id="kontakt"><div class="container">
<p class="eyebrow">{t["eyebrow"]["c"]}</p><h2>{t["c_h"]}</h2><p class="sub">{t["c_sub"]}</p>
<div class="contact-grid">
<div class="contact-info">
<div><div class="ico">{ICONS["phone"]}</div><div><strong>{t["c_phone"]}</strong><a href="{CO["phone_href"]}">{CO["phone"]}</a></div></div>
<div><div class="ico">{ICONS["wa"]}</div><div><strong>{t["c_wa"]}</strong><a href="{CO["wa_href"]}{t["wa_msg"]}" target="_blank" rel="noopener">{CO["wa"]}</a></div></div>
<div><div class="ico">{ICONS["mail"]}</div><div><strong>{t["c_mail"]}</strong><a href="mailto:{CO["email"]}">{CO["email"]}</a></div></div>
<div><div class="ico">{ICONS["pin"]}</div><div><strong>{t["c_addr"]}</strong><span>{CO["street"]}<br>{CO["city"]}</span></div></div>
<div><div class="ico">{ICONS["clock"]}</div><div><strong>{t["c_hours"]}</strong><span>{t["c_hours_v"]}</span></div></div>
</div>
<form id="form" action="https://formspree.io/f/YOUR_FORM_ID" method="POST">
<div class="row2"><label>{t["f_name"]}<input name="name" required></label><label>{t["f_phone"]}<input name="phone" type="tel" required></label></div>
<div class="row2"><label>{t["f_email"]}<input name="email" type="email"></label><label>{t["f_service"]}<select name="service">{opts}</select></label></div>
<label>{t["f_msg"]}<textarea name="message"></textarea></label>
<label class="check"><input type="checkbox" required><span>{t["f_check"]}</span></label>
<button class="btn btn-primary" type="submit">{t["f_btn"]}</button>
<p id="ok" hidden style="color:var(--orange);font-weight:600">{t["f_ok"]}</p>
</form>
</div></div></section>

<footer class="site"><div class="container">
<div class="foot-grid">
<div><a class="logo" href="#top" style="font-size:1.5rem">{LOGO}<span>ROHR<b>WERK</b></span></a><p style="margin-top:.8rem;max-width:320px">{t["ft_about"]}</p></div>
<div><h4>{t["ft_services"]}</h4><ul>{ft_services}</ul></div>
<div><h4>{t["ft_area"]}</h4><ul>{ft_area}</ul></div>
<div><h4>{t["ft_legal"]}</h4><ul>{legal}</ul></div>
</div>
<div class="copy"><span>© 2026 {CO["name"]} · {t["copy"]}</span><span>{legal_inline}</span></div>
</div><div class="foot-wave"></div></footer>
<div class="float-stack"><a class="float-wa" href="{CO["wa_href"]}{t["wa_msg"]}" target="_blank" rel="noopener" aria-label="WhatsApp">{ICONS["wa"]}</a><a class="float-call" href="{CO["phone_href"]}" aria-label="{t["nav_cta"]}">{ICONS["phone"]}</a></div>
<script>
document.getElementById('burger').onclick=()=>document.getElementById('menu').classList.toggle('open');
document.querySelectorAll('#menu a').forEach(a=>a.onclick=()=>document.getElementById('menu').classList.remove('open'));
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target)}}}}),{{threshold:.05,rootMargin:'0px 0px -5% 0px'}});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
document.getElementById('form').addEventListener('submit',e=>{{const f=e.target;if(f.action.includes('YOUR_FORM_ID')){{e.preventDefault();f.reset();document.getElementById('ok').hidden=false;}}}});
</script>
</body></html>'''

def legal_page(t, title, body):
    return f'''<!DOCTYPE html><html lang="{t["lang"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} – ROHRWERK</title><meta name="robots" content="noindex"><link rel="stylesheet" href="{t["css"]}style.css">
<script>document.documentElement.classList.add("js")</script></head>
<body><header><div class="container"><nav><a class="logo" href="{t["self_href"]}">{LOGO}<span>ROHR<b>WERK</b></span></a></nav></div></header>
<section><div class="container" style="max-width:800px"><h2>{title}</h2>{body}</div></section></body></html>'''

if __name__ == "__main__":
    open(os.path.join(ROOT,"index.html"),"w").write(page(T["de"]))
    open(os.path.join(ROOT,"en","index.html"),"w").write(page(T["en"]))
    de=T["de"]; en=T["en"]
    open(os.path.join(ROOT,"impressum.html"),"w").write(legal_page(de,"Impressum",f"<p>Angaben gemäß § 5 TMG</p><p><strong>{CO['name']}</strong><br>Inhaber: [Name]<br>{CO['street']}<br>{CO['city']}</p><p>Telefon: {CO['phone']}<br>E-Mail: {CO['email']}</p><p>Umsatzsteuer-ID: [DE…]<br>Handwerkskammer: [HWK …]<br>Berufsbezeichnung: Installateur- und Heizungsbauer (verliehen in Deutschland)</p>"))
    open(os.path.join(ROOT,"datenschutz.html"),"w").write(legal_page(de,"Datenschutzerklärung","<p>[Hier die vollständige Datenschutzerklärung einfügen – z. B. mit einem Generator wie e-recht24.de oder datenschutz-generator.de erstellen. Pflichtangaben: Verantwortlicher, Hosting, Kontaktformular, Google Ads/Analytics, Betroffenenrechte.]</p>"))
    open(os.path.join(ROOT,"en","imprint.html"),"w").write(legal_page(en,"Imprint",f"<p>Information according to § 5 TMG</p><p><strong>{CO['name']}</strong><br>Owner: [Name]<br>{CO['street']}<br>{CO['city']}</p><p>Phone: {CO['phone']}<br>Email: {CO['email']}</p><p>VAT ID: [DE…]<br>Chamber of Crafts: [HWK …]</p>"))
    open(os.path.join(ROOT,"en","privacy.html"),"w").write(legal_page(en,"Privacy Policy","<p>[Insert the full privacy policy here – generate it with a tool such as e-recht24.de or datenschutz-generator.de. Required: controller, hosting, contact form, Google Ads/Analytics, data subject rights.]</p>"))
    print("built")
