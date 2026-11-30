# -*- coding: utf-8 -*-
"""Testi del sito. Tutto ciò che è tra [parentesi quadre] è da confermare."""

BRAND = "Bari Car Care"
MARK = "BC"
WA = "393805826738"
WA_TXT = "+39 380 582 6738"
FORMSPREE = "https://formspree.io/f/mlgkbbkv"
BASE = "https://borse-antifurto.netlify.app"

ZONE = ["Bari", "Modugno", "Triggiano", "Valenzano", "Capurso", "Casamassima",
        "Bitonto", "Bitritto", "Adelfia", "Noicattaro", "Mola di Bari", "Giovinazzo",
        "Molfetta", "Palo del Colle", "Gioia del Colle", "Altamura", "Monopoli", "Conversano"]

SERVICES = [
 dict(
  slug="oscuramento-vetri-bari", name="Oscuramento vetri", short="Pellicole per vetri posteriori e lunotto",
  title="Oscuramento vetri auto a Bari · pellicole omologate | Bari Car Care",
  desc="Oscuramento vetri auto a Bari con pellicole omologate: privacy, meno calore e protezione UV. Prova le gradazioni dal 5% al 50% e chiedi un preventivo.",
  h1="Oscuramento vetri a Bari", h1s="Pellicole omologate, taglio su misura",
  lead="Più privacy, abitacolo più fresco d'estate e interni protetti dai raggi UV. Le pellicole si applicano a mano sui vetri laterali posteriori e sul lunotto, tagliate sul modello della tua auto.",
  facts=[("5–50%","gradazioni disponibili"),("Omologate","con marchio sul vetro"),("[Mezza giornata]","tempo medio, da confermare")],
  widget="tint",
  box=("Quando conviene",["Auto parcheggiata al sole tutto il giorno","Seggiolini e bambini sui sedili posteriori","Oggetti in vista nell'abitacolo","Vecchia pellicola viola o con bolle da sostituire"]),
  body=[
   ("Cosa dice la legge", "<p>In Italia le pellicole oscuranti si possono montare sui <strong>vetri laterali posteriori e sul lunotto</strong>, purché omologate e con il marchio di omologazione visibile. Parabrezza e vetri anteriori devono restare trasparenti. Per questo lavoriamo solo con pellicole certificate e ti diciamo prima cosa si può montare sulla tua auto.</p>"),
   ("Gradazione: come scegliere", "<p>La percentuale indica quanta luce passa: <strong>più è bassa, più il vetro è scuro</strong>. Il 5% è l'effetto «limousine», il 20% è il più richiesto, il 50% è leggero e serve soprattutto a fermare calore e UV. Puoi provarle qui sopra sul simulatore e poi dal vivo, sull'auto.</p>"),
   ("Rimozione delle vecchie pellicole", "<p>Le pellicole economiche col tempo diventano viola, fanno bolle o si staccano dai bordi. Si possono togliere senza rovinare le resistenze del lunotto: si rimuove la pellicola, si pulisce la colla e si monta quella nuova.</p>"),
  ],
  steps=[("Scelta","Guardi le gradazioni dal vivo sulla tua auto e scegli."),("Pulizia","Vetri sgrassati e decontaminati, guarnizioni protette."),("Taglio e posa","Pellicola tagliata sul modello e applicata a mano."),("Asciugatura","Nei primi giorni non si abbassano i finestrini.")],
  faq=[
   ("Si possono oscurare i vetri anteriori?","No: in Italia parabrezza e vetri laterali anteriori devono restare trasparenti. Le pellicole oscuranti omologate si montano sui laterali posteriori e sul lunotto."),
   ("Dopo quanto posso abbassare i finestrini?","Di solito si aspettano alcuni giorni, il tempo che la pellicola asciughi del tutto. Lo specialista ti dice il tempo giusto in base alla stagione."),
   ("La pellicola rovina le resistenze del lunotto?","No, se montata e rimossa correttamente. Le resistenze restano sotto la pellicola e continuano a funzionare."),
   ("Quanto costa oscurare i vetri a Bari?","Dipende da modello, numero di vetri e tipo di pellicola. Mandaci marca e modello dell'auto e ti rispondiamo con il prezzo."),
  ],
  rel=["pellicola-ppf-bari","wrapping-auto-bari","luci-led-car-audio-bari"], zone="Vetri"),
 dict(
  slug="lucidatura-auto-bari", name="Lucidatura e correzione vernice", short="Via swirl, ologrammi e opacità",
  title="Lucidatura auto a Bari · correzione della vernice | Bari Car Care",
  desc="Lucidatura auto a Bari: correzione della vernice in una o due fasi per togliere swirl, ologrammi, opacità e micrograffi. Preventivo su foto via WhatsApp.",
  h1="Lucidatura auto a Bari", h1s="Correzione della vernice",
  lead="Swirl a ragnatela, ologrammi, vernice opaca dopo anni di sole e lavaggi automatici: la lucidatura toglie lo strato rovinato del trasparente e riporta il riflesso netto.",
  facts=[("1 o 2 fasi","in base allo stato della vernice"),("Lavaggio incluso","con decontaminazione"),("Su foto","preventivo prima di iniziare")],
  img=("lucidatura.webp","Correzione della vernice con lucidatrice roto-orbitale su una fiancata nera"),
  box=("Cosa toglie",["Swirl: cerchi sottili intorno al riflesso della luce","Ologrammi lasciati da lucidature fatte male","Opacità e vernice «spenta» dal sole","Segni dei rulli dell'autolavaggio","Aloni e macchie di calcare non profonde"]),
  body=[
   ("One-step o correzione in 2 fasi", "<p>Il <strong>one-step</strong> è un solo passaggio di lucidatura: va bene per auto tenute bene che hanno perso brillantezza. La <strong>correzione in 2 fasi</strong> prevede prima un taglio, che toglie i difetti, poi una finitura che riporta la profondità del colore: è il lavoro giusto per vernici scure piene di swirl.</p>"),
   ("Quello che la lucidatura non fa", "<p>Se un graffio blocca l'unghia, ha passato il trasparente: la lucidatura lo attenua ma non lo cancella. Lo vediamo dalle foto e te lo diciamo prima di iniziare, non dopo. Per bolli e ammaccature c'è il <a href=\"/levabolli-bari/\">levabolli senza verniciatura</a>.</p>"),
   ("Dopo la lucidatura: proteggere", "<p>Una vernice appena corretta va protetta, altrimenti in pochi mesi torna come prima. Si può chiudere con un sigillante oppure con un <a href=\"/trattamento-ceramico-bari/\">trattamento ceramico</a>, che dura molto di più e rende il lavaggio più facile.</p>"),
  ],
  steps=[("Foto","Due foto della vernice al sole o con la torcia del telefono."),("Lavaggio","Lavaggio a mano, decontaminazione, mascheratura di plastiche e guarnizioni."),("Correzione","Taglio e finitura pannello per pannello, controllo con la luce."),("Protezione","Sigillante o ceramico, e controllo finale insieme a te.")],
  faq=[
   ("La lucidatura consuma la vernice?","Toglie pochi micron di trasparente, la parte rovinata. Per questo non si lucida più del necessario: su un'auto quasi nuova basta un passaggio leggero."),
   ("Quanto dura il risultato?","Dipende da come lavi l'auto. Con lavaggi a mano e una protezione (sigillante o ceramico) il risultato dura a lungo; i rulli dell'autolavaggio riportano gli swirl in poco tempo."),
   ("Toglie tutti i graffi?","Toglie swirl, ologrammi e micrograffi. I graffi profondi, che bloccano l'unghia, si attenuano ma restano visibili."),
   ("Quanto costa una lucidatura auto a Bari?","Il prezzo cambia con le dimensioni dell'auto e lo stato della vernice. Mandaci due foto su WhatsApp e ti diciamo quale lavoro serve e quanto costa."),
  ],
  rel=["trattamento-ceramico-bari","ripristino-fari-bari","pellicola-ppf-bari"], zone="Carrozzeria"),
 dict(
  slug="trattamento-ceramico-bari", name="Trattamento ceramico", short="Protezione lunga per la vernice",
  title="Trattamento ceramico auto a Bari · coating per vernice | Bari Car Care",
  desc="Trattamento ceramico auto a Bari: protezione della vernice che dura anni, effetto idrorepellente e lavaggi più facili. Si applica dopo la lucidatura.",
  h1="Trattamento ceramico a Bari", h1s="Coating per la vernice",
  lead="Uno strato protettivo sopra la vernice: l'acqua scivola via, lo sporco si attacca meno e il lucido dura molto più di una cera o di un sigillante.",
  facts=[("Anni","di protezione, in base al prodotto"),("Idrorepellente","l'acqua scivola via"),("Dopo la lucidatura","su vernice corretta")],
  img=("microfibra.webp","Rifinitura a mano con panno in microfibra sulla carrozzeria"),
  box=("Ideale per",["Auto nuove o appena ritirate dal concessionario","Auto appena lucidate","Chi lava l'auto a mano e vuole farlo più in fretta","Auto che dormono all'aperto"]),
  body=[
   ("Cos'è un trattamento ceramico", "<p>È un rivestimento liquido, a base di silice, che una volta indurito forma uno strato duro e trasparente sopra il trasparente originale. Non è una pellicola e non si vede: si nota solo nel riflesso più profondo e nel modo in cui l'acqua scivola via a goccioline.</p>"),
   ("Ceramico, sigillante o PPF?", "__CMP__"),
   ("Prima la correzione, poi il ceramico", "<p>Il ceramico «congela» la vernice com'è: se sotto ci sono swirl, restano lì per anni. Per questo, salvo auto nuove perfette, prima si fa una <a href=\"/lucidatura-auto-bari/\">lucidatura</a> e solo dopo si applica il coating.</p>"),
  ],
  steps=[("Valutazione","Guardiamo la vernice e decidiamo se serve correggerla."),("Preparazione","Lavaggio, decontaminazione e, se serve, lucidatura."),("Applicazione","Il coating si stende pannello per pannello e si lascia indurire."),("Consigli","Ti spieghiamo come lavare l'auto per farlo durare.")],
  faq=[
   ("Quanto dura un trattamento ceramico?","Da uno a diversi anni: dipende dal prodotto scelto e da come lavi l'auto. Con lavaggi a mano e shampoo neutri dura di più."),
   ("Protegge dai graffi?","Rende la superficie più resistente ai micrograffi dei lavaggi, ma non ferma sassi e urti. Per quelli serve la pellicola PPF."),
   ("Si può fare su un'auto nuova?","Sì, è il momento migliore: la vernice è ancora integra. A volte serve comunque una leggera lucidatura per togliere i segni della consegna."),
   ("Quanto costa il trattamento ceramico a Bari?","Dipende dalle dimensioni dell'auto, dallo stato della vernice e dal prodotto. Scrivici modello e anno e ti mandiamo il preventivo."),
  ],
  rel=["lucidatura-auto-bari","pellicola-ppf-bari","pulizia-interni-auto-bari"], zone="Carrozzeria"),
 dict(
  slug="pellicola-ppf-bari", name="Pellicola protettiva PPF", short="Contro sassi, graffi e urti",
  title="Pellicola protettiva PPF a Bari · paint protection film | Bari Car Care",
  desc="Pellicola PPF a Bari: protezione trasparente per vernice e fari contro sassi, graffi e piccoli urti. Frontale, zone di carico o auto intera.",
  h1="Pellicola PPF a Bari", h1s="Paint protection film",
  lead="Una pellicola trasparente e spessa che si stende sulla vernice e prende i colpi al posto suo: sassolini in autostrada, graffi delle borse, piccoli urti in parcheggio.",
  facts=[("Trasparente","o in versione opaca"),("Auto intera","o solo le zone esposte"),("Rimovibile","senza danni alla vernice")],
  box=("Le zone più protette",["Paraurti anteriore e cofano","Fari","Specchietti","Montanti e bordo del tetto","Soglia del bagagliaio","Interno delle maniglie"]),
  body=[
   ("Cosa fa la PPF", "<p>La PPF (paint protection film) è una pellicola in poliuretano trasparente, molto più spessa di una pellicola per wrapping. Assorbe gli impatti dei sassolini e i graffi leggeri: molte pellicole di qualità hanno anche uno strato «autorigenerante» che fa sparire i segni sottili con il calore.</p>"),
   ("Frontale o auto intera", "<p>La soluzione più scelta è il <strong>pacchetto frontale</strong>: paraurti, cofano, parafanghi, fari e specchietti, cioè le parti che prendono i sassi. Su auto di valore o colori delicati si può coprire tutta la carrozzeria.</p>"),
   ("PPF e ceramico insieme", "<p>Si possono combinare: PPF sulle zone esposte e <a href=\"/trattamento-ceramico-bari/\">trattamento ceramico</a> su tutto il resto, anche sopra la pellicola, per un lavaggio più facile.</p>"),
  ],
  steps=[("Scelta delle zone","Decidiamo insieme cosa coprire in base all'uso dell'auto."),("Preparazione","Lavaggio, decontaminazione e, se serve, lucidatura."),("Posa","Pellicola sagomata sul modello e applicata a mano."),("Controllo","Bordi rifiniti e controllo con la luce.")],
  faq=[
   ("La PPF si vede?","Una pellicola di qualità, posata bene, non si nota. Esistono anche versioni opache per trasformare una vernice lucida in satinata."),
   ("Quanto dura?","In genere diversi anni: i produttori danno garanzie pluriennali contro ingiallimento e distacco. Dipende dalla pellicola scelta."),
   ("Si può togliere?","Sì, a fine vita si rimuove senza rovinare la vernice originale, che sotto è rimasta protetta."),
   ("Quanto costa la PPF a Bari?","Dipende da quante zone si coprono e dalla pellicola. Indicaci auto e zone e ti mandiamo il preventivo."),
  ],
  rel=["trattamento-ceramico-bari","wrapping-auto-bari","lucidatura-auto-bari"], zone="Frontale"),
 dict(
  slug="wrapping-auto-bari", name="Wrapping e cambio colore", short="Tetto nero, dechrome, auto intera",
  title="Wrapping auto a Bari · cambio colore e tetto nero | Bari Car Care",
  desc="Wrapping auto a Bari: cambio colore con pellicole, tetto nero, dechrome, specchietti e dettagli. Reversibile e protegge la vernice originale.",
  h1="Wrapping auto a Bari", h1s="Cambio colore con pellicola",
  lead="Cambiare colore all'auto senza verniciarla: lucido, opaco, satinato, metallizzato. Oppure solo i dettagli: tetto nero, cromature in nero, specchietti, calotte.",
  facts=[("Reversibile","si toglie e torna l'originale"),("Lucido o opaco","decine di finiture"),("Anche parziale","tetto, dettagli, dechrome")],
  box=("Lavori più richiesti",["Tetto nero lucido","Dechrome: cromature in nero","Calotte degli specchietti","Cambio colore completo","Fari e fanali fumé, dove consentito"]),
  body=[
   ("Wrapping o verniciatura?", "<p>Il wrapping costa in genere meno di una verniciatura di qualità, si fa in pochi giorni e soprattutto <strong>è reversibile</strong>: quando vendi l'auto puoi tornare al colore originale, che sotto la pellicola è rimasto protetto.</p>"),
   ("Cambio colore e libretto", "<p>Se cambi il colore di tutta l'auto, in Italia va aggiornata la carta di circolazione. Per tetto, specchietti e dettagli non serve. Ti diciamo prima cosa comporta il lavoro che hai in mente.</p>"),
   ("Cura della pellicola", "<p>Una pellicola da wrapping si lava a mano, senza idropulitrice troppo vicina ai bordi. Si può proteggere con un <a href=\"/trattamento-ceramico-bari/\">trattamento ceramico</a> specifico per pellicole.</p>"),
  ],
  steps=[("Campioni","Scegli colore e finitura dai campioni dal vivo."),("Preparazione","Lavaggio, decontaminazione, smontaggio di maniglie e fregi dove serve."),("Posa","Pellicola applicata e rifinita a mano sui bordi."),("Consegna","Controllo finale e consigli per i primi lavaggi.")],
  faq=[
   ("Quanto dura un wrapping?","Diversi anni, in base alla pellicola, al colore e a quanto sta al sole l'auto."),
   ("Rovina la vernice quando si toglie?","No, se la vernice è originale e in buono stato. Su vernici rifatte male c'è il rischio che si stacchi, per questo la controlliamo prima."),
   ("Devo aggiornare il libretto?","Solo per il cambio colore completo. Per tetto, specchietti e dettagli non serve."),
   ("Quanto costa il wrapping a Bari?","Dipende da quanta superficie si copre e dalla pellicola. Per il tetto o i dettagli bastano un modello e una foto per il preventivo."),
  ],
  rel=["pellicola-ppf-bari","oscuramento-vetri-bari","luci-led-car-audio-bari"], zone="Tetto"),
 dict(
  slug="pulizia-interni-auto-bari", name="Pulizia e sanificazione interni", short="Sedili, moquette, pelle, odori",
  title="Pulizia interni auto a Bari · sanificazione e lavaggio sedili | Bari Car Care",
  desc="Pulizia interni auto a Bari: lavaggio sedili in tessuto, pulizia e nutrimento della pelle, moquette, cielo e sanificazione contro gli odori.",
  h1="Pulizia interni auto a Bari", h1s="Sedili, pelle, moquette, odori",
  lead="Macchie sui sedili, peli di cane, odore di fumo o di umido, pelle secca e lucida: la pulizia profonda degli interni riporta l'abitacolo com'era.",
  facts=[("Tessuto e pelle","prodotti diversi per ogni materiale"),("Odori","sanificazione dell'abitacolo"),("Prima di vendere","l'auto fa un'altra impressione")],
  box=("Cosa comprende",["Aspirazione profonda di sedili, moquette e bagagliaio","Lavaggio dei sedili in tessuto con estrazione","Pulizia e nutrimento della pelle","Plastiche, cruscotto, bocchette e vetri interni","Cielo dell'auto, dove serve","Sanificazione contro gli odori"]),
  body=[
   ("Tessuto, pelle, alcantara", "<p>Ogni materiale ha il suo prodotto: il tessuto si lava ed estrae con macchine apposite, la pelle si pulisce con detergenti delicati e poi si nutre, l'alcantara si tratta a secco o quasi. Usare il prodotto sbagliato lascia aloni o secca i materiali.</p>"),
   ("Odori: fumo, animali, umido", "<p>L'odore resta nei tessuti e nell'impianto di climatizzazione. Dopo la pulizia profonda si sanifica l'abitacolo; se l'odore viene dal climatizzatore, si consiglia anche la sostituzione del filtro abitacolo.</p>"),
   ("Prima di vendere l'auto", "<p>Interni puliti e senza odori sono la prima cosa che nota chi compra un'usato. Unita a una <a href=\"/lucidatura-auto-bari/\">lucidatura</a> e al <a href=\"/ripristino-fari-bari/\">ripristino dei fari</a>, cambia il modo in cui l'auto si presenta.</p>"),
  ],
  steps=[("Foto","Mandaci qualche foto di sedili e macchie più evidenti."),("Aspirazione","Tutto l'abitacolo, bagagliaio compreso."),("Lavaggio","Sedili, moquette, pelle e plastiche, ognuno con il suo prodotto."),("Asciugatura","L'auto torna asciutta e senza odori.")],
  faq=[
   ("Quanto tempo ci vuole?","In genere una giornata, perché i tessuti devono asciugare. Dipende da quanto è sporca l'auto."),
   ("Togliete anche le macchie vecchie?","Molte sì. Alcune macchie su tessuti chiari o pelle rovinata possono attenuarsi senza sparire del tutto: lo vediamo dalle foto."),
   ("Funziona contro l'odore di fumo?","La pulizia profonda e la sanificazione riducono molto l'odore. Su auto di fumatori di lunga data può servire più di un trattamento."),
   ("Quanto costa la pulizia interni a Bari?","Dipende dalle dimensioni dell'auto e da quanto è sporca. Con qualche foto ti diamo il prezzo."),
  ],
  rel=["lucidatura-auto-bari","ripristino-fari-bari","trattamento-ceramico-bari"], zone="Interni"),
 dict(
  slug="ripristino-fari-bari", name="Ripristino fari", short="Fari gialli od opachi di nuovo trasparenti",
  title="Ripristino fari a Bari · fari gialli e opachi | Bari Car Care",
  desc="Ripristino fari a Bari: fari gialli e opachi tornano trasparenti con carteggiatura, lucidatura e protezione UV. Più luce di notte e auto più curata.",
  h1="Ripristino fari a Bari", h1s="Fari gialli e opachi",
  lead="Con il sole il policarbonato dei fari ingiallisce e diventa opaco: l'auto sembra più vecchia e di notte la luce si disperde. Il ripristino li riporta trasparenti.",
  facts=[("Più luce","fascio di nuovo netto"),("Protezione UV","contro il nuovo ingiallimento"),("[Circa un'ora]","tempo medio, da confermare")],
  box=("Quando serve",["Fari gialli o con una patina opaca","Luce debole o sparsa di notte","Prima della revisione","Prima di vendere l'auto"]),
  body=[
   ("Perché i fari ingialliscono", "<p>I fari moderni sono in policarbonato con uno strato protettivo di fabbrica. Il sole lo consuma: sotto, la plastica si ossida e diventa gialla e opaca. A Bari, con tante ore di sole, succede prima che altrove.</p>"),
   ("Come si fa", "<p>Si toglie lo strato ossidato con carte abrasive sempre più fini, si lucida fino a riportare la trasparenza e si chiude con una <strong>protezione UV</strong>. Senza quest'ultimo passaggio il faro torna giallo in pochi mesi.</p>"),
   ("Quando non basta", "<p>Se l'opacità è dentro il faro, o il faro è incrinato o con condensa, il ripristino esterno non basta e va valutata la sostituzione. Lo vediamo dalle foto.</p>"),
  ],
  steps=[("Foto","Una foto dei fari da vicino, di giorno."),("Carteggiatura","Si toglie lo strato ossidato."),("Lucidatura","Il policarbonato torna trasparente."),("Protezione UV","Per non far tornare il giallo.")],
  faq=[
   ("Quanto dura il ripristino?","Con la protezione UV dura molto più a lungo dei kit fai-da-te, che spesso non la hanno. Una PPF sui fari li protegge ancora di più."),
   ("Aiuta a passare la revisione?","Fari più trasparenti fanno più luce e l'assetto si legge meglio. Se il problema è la regolazione o una lampada, va sistemato a parte."),
   ("Si può fare su tutti i fari?","Su quasi tutti i fari in policarbonato. Non serve sui fari in vetro delle auto d'epoca."),
   ("Quanto costa a Bari?","Il prezzo è per la coppia di fari. Mandaci una foto e ti rispondiamo."),
  ],
  rel=["lucidatura-auto-bari","pellicola-ppf-bari","luci-led-car-audio-bari"], zone="Fari"),
 dict(
  slug="levabolli-bari", name="Levabolli senza verniciatura", short="Bolli da grandine e da parcheggio",
  title="Levabolli a Bari · riparazione bolli senza verniciatura | Bari Car Care",
  desc="Levabolli a Bari: riparazione di bolli da grandine, parcheggio e portiere senza verniciare, quando la vernice non è rotta. Valutazione su foto.",
  h1="Levabolli a Bari", h1s="Bolli senza verniciatura",
  lead="Il bollo della portiera in parcheggio, la grandine, il colpo del carrello: se la vernice non è rotta, spesso il bollo si toglie da dietro la lamiera, senza stucco e senza verniciare.",
  facts=[("Niente stucco","vernice originale intatta"),("Grandine","anche molti bolli piccoli"),("Su foto","prima valutazione gratuita")],
  box=("Si può fare se",["La vernice non è crepata né scheggiata","Il bollo non è su una piega molto marcata","Si arriva dietro la lamiera o si può tirare da fuori","Il pannello non è già stuccato"]),
  body=[
   ("Come funziona il levabolli", "<p>Lo specialista lavora con leve e punte da dietro il pannello, o tira il bollo dall'esterno con colle apposite, e riporta la lamiera in forma poco alla volta, controllando con una lampada a righe. La vernice originale resta quella di fabbrica.</p>"),
   ("Perché conviene", "<p>Niente stucco, niente verniciatura, niente differenze di colore tra i pannelli. Il lavoro è più rapido di una riparazione in carrozzeria e l'auto mantiene la vernice originale, che conta quando la vendi.</p>"),
   ("Quando serve la carrozzeria", "<p>Se la vernice è crepata, il bollo è molto profondo o su una piega netta, serve una riparazione tradizionale. Dalle foto ti diciamo subito quale strada conviene.</p>"),
  ],
  steps=[("Foto","Il bollo da vicino e da lontano, con la luce di lato."),("Valutazione","Ti diciamo se si può fare senza verniciare."),("Riparazione","La lamiera torna in forma poco alla volta."),("Controllo","Con la lampada a righe, insieme a te.")],
  faq=[
   ("Funziona sui danni da grandine?","Sì, è la tecnica più usata per la grandine, quando la vernice non è rotta. Su molti bolli il lavoro richiede più tempo."),
   ("Il bollo sparisce del tutto?","Nella maggior parte dei casi non si vede più. Su bolli profondi o su pieghe può restare un segno leggero: lo diciamo prima."),
   ("Quanto ci vuole?","Un bollo da parcheggio spesso si sistema in poche ore; la grandine richiede di più."),
   ("Quanto costa il levabolli a Bari?","Dipende da numero, dimensione e posizione dei bolli. Con le foto ti diamo un prezzo."),
  ],
  rel=["lucidatura-auto-bari","pellicola-ppf-bari","wrapping-auto-bari"], zone="Fiancata"),
 dict(
  slug="luci-led-car-audio-bari", name="Luci LED e car audio", short="LED interni, autoradio, altoparlanti",
  title="Luci LED e car audio a Bari · installazione | Bari Car Care",
  desc="Luci LED e car audio a Bari: luci interne, battitacco illuminati, autoradio e schermi Android, altoparlanti con supporti dedicati. Installazione su misura.",
  h1="LED e car audio a Bari", h1s="Luci, autoradio, altoparlanti",
  lead="Luci interne che non sembrano più quelle di un'auto di vent'anni fa, un'autoradio con Android Auto e CarPlay, altoparlanti che suonano davvero: installati bene, senza fili a vista.",
  facts=[("Su misura","supporti per il modello"),("CarPlay e Android Auto","sulle auto che non li hanno"),("Omologati","dove serve per legge")],
  box=("Lavori più richiesti",["Luci interne e bagagliaio a LED","Battitacco illuminati","Autoradio e schermi Android","Altoparlanti con supporti dedicati","Telecamera di retromarcia","Lampade di ricambio"]),
  body=[
   ("LED: cosa si può montare", "<p>Le luci interne si possono passare a LED liberamente. Per <strong>fari e luci esterne</strong> in Italia si possono usare solo lampade omologate per quel faro: ti diciamo prima cosa è in regola sulla tua auto, per non avere problemi alla revisione.</p>"),
   ("Autoradio e schermi", "<p>Su molte auto si può sostituire la radio originale con uno schermo con Android Auto e Apple CarPlay, mantenendo i comandi al volante. Si usano mascherine e cablaggi specifici per il modello, così il cruscotto resta pulito.</p>"),
   ("Altoparlanti", "<p>Gli altoparlanti di serie sono spesso il punto debole. Si cambiano con modelli migliori montati su supporti dedicati, senza tagliare i pannelli delle portiere.</p>"),
  ],
  steps=[("Richiesta","Dicci auto, anno e cosa vuoi installare."),("Proposta","Ti consigliamo i componenti adatti al modello."),("Installazione","Cablaggi puliti, nessun filo a vista."),("Prova","Controllo di tutto insieme a te.")],
  faq=[
   ("I fari LED sono legali?","Solo se la lampada è omologata per quel faro specifico. Le luci interne invece si possono cambiare liberamente."),
   ("Perdo i comandi al volante con la nuova autoradio?","Di solito no: con l'interfaccia giusta restano funzionanti. Dipende dal modello, lo verifichiamo prima."),
   ("Posso portare i miei componenti?","Si può valutare. Lo specialista deve prima verificare che siano adatti all'auto."),
   ("Quanto costa?","Dipende dai componenti scelti. Scrivici auto, anno e cosa vuoi montare."),
  ],
  rel=["oscuramento-vetri-bari","wrapping-auto-bari","pulizia-interni-auto-bari"], zone="Interni"),
]

FINDER = [
 dict(id="fari", x=112, y=46, zone="Fari", title="Fari gialli o deboli?", text="Il sole opacizza il policarbonato. Si riporta trasparente; dentro si possono montare LED omologati.", links=["ripristino-fari-bari","luci-led-car-audio-bari","pellicola-ppf-bari"]),
 dict(id="cofano", x=180, y=112, zone="Cofano e frontale", title="Sassi e swirl sul cofano?", text="È la parte che soffre di più: sassolini in autostrada, insetti, lavaggi veloci.", links=["pellicola-ppf-bari","lucidatura-auto-bari","trattamento-ceramico-bari"]),
 dict(id="interni", x=180, y=292, zone="Abitacolo", title="Interni da rifare?", text="Macchie, odori, pelle secca, autoradio vecchia: dentro si lavora su pulizia ed elettronica.", links=["pulizia-interni-auto-bari","luci-led-car-audio-bari"]),
 dict(id="tetto", x=180, y=372, zone="Tetto", title="Tetto nero o vernice bruciata?", text="Il tetto prende più sole di tutto: si può rivestire in nero lucido o proteggere.", links=["wrapping-auto-bari","trattamento-ceramico-bari"]),
 dict(id="fiancata", x=66, y=336, zone="Fiancata e portiere", title="Bolli e segni sulle portiere?", text="Parcheggi stretti e portiere degli altri: i bolli si tolgono senza verniciare, i segni con la lucidatura.", links=["levabolli-bari","lucidatura-auto-bari"]),
 dict(id="vetri", x=180, y=452, zone="Vetri e lunotto", title="Troppo sole in abitacolo?", text="Pellicole omologate sui vetri posteriori e sul lunotto: privacy, meno calore, niente UV.", links=["oscuramento-vetri-bari","wrapping-auto-bari"]),
]

HOME_FAQ = [
 ("Siete un'officina o un servizio di prenotazione?","Lavoriamo con specialisti di Bari e provincia, ognuno dedicato a un servizio: chi oscura i vetri non è la stessa persona che toglie i bolli. Tu ci scrivi una volta, noi ti mettiamo in contatto con lo specialista giusto e ti diamo il preventivo."),
 ("Come funziona il preventivo?","Ci mandi auto, servizio e qualche foto su WhatsApp o con il modulo. Ti rispondiamo con cosa si può fare e quanto costa. Il preventivo è gratuito e non ti impegna."),
 ("Venite a domicilio?","Alcuni lavori, come lucidatura e pulizia interni, si possono fare a domicilio se c'è uno spazio coperto. Oscuramento vetri, PPF, wrapping e levabolli si fanno in officina, perché serve un ambiente pulito e chiuso."),
 ("In quali zone lavorate?","Bari e provincia. Per i comuni più lontani ti diciamo subito se e dove si può fare il lavoro."),
]
