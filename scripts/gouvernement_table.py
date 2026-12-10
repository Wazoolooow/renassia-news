#!/usr/bin/env python3
"""Tableau du 38e gouvernement d'Israël (Eisenkot, investi le 10 décembre 2026), prêt à coller dans billet.json.

  python3 scripts/gouvernement_table.py --lang fr|en|he

Données préparées le soir du 10 décembre 2026 (Wikipédia, JPost, Times of Israel, NBC, i24).
Points NON confirmés au moment de la préparation (à revérifier le matin avant de publier):
  - Justice: Forer (JPost) ou poste encore vacant (Wikipédia)
  - Travail / Égalité sociale: Lazimi (JPost) ou Forer (Wikipédia)
  - Jérusalem, Néguev, Galilée: Porush (JPost) ou vacant (Wikipédia)
  - Porush et Stark (Judaïsme unifié de la Torah) auraient voté CONTRE le gouvernement et manqué la prestation de serment (Times of Israel, 22h51): sont-ils vraiment ministres?
Si la liste a changé, corriger directement le tableau dans billet.json (ne pas modifier ce fichier).
"""
import sys

# (poste fr, poste en, poste he, nom fr/en, nom he, parti fr, parti en, parti he, cv fr, cv en, cv he)
ROWS = [
 ("Premier ministre, Intérieur", "Prime Minister, Interior", "ראש הממשלה, הפנים",
  "Gadi Eisenkot", "גדי איזנקוט", "Yashar", "Yashar", "ישר!",
  "Ex-chef d'état-major (2015-2019), officier de la brigade Golani; ministre sans portefeuille du cabinet de guerre 2023-2024; fondateur de Yashar. Aucune gestion civile d'un ministère.",
  "Former chief of staff (2015-2019), Golani officer; minister without portfolio in the war cabinet 2023-2024; founder of Yashar. No civilian ministry management.",
  "רמטכ\"ל לשעבר (2015-2019), קצין בחטיבת גולני; שר בלי תיק בקבינט המלחמה 2023-2024; מייסד ישר!. ללא ניהול אזרחי של משרד."),
 ("Défense, vice-Premier ministre", "Defense, Deputy PM", "שר הביטחון, סגן ראש הממשלה",
  "Avigdor Liberman", "אביגדור ליברמן", "Yisrael Beytenu", "Yisrael Beytenu", "ישראל ביתנו",
  "Né à Chișinău en 1958; ex-directeur du Likud puis du cabinet du Premier ministre; fondateur du parti (1999); Infrastructures, Transports, Affaires étrangères, Défense (2016-2018), Finances (2021-2022). A claqué la porte de la Défense en 2018 contre un cessez-le-feu avec le Hamas.",
  "Born in Chișinău in 1958; former Likud director-general and PM's chief of staff; founder of the party (1999); Infrastructure, Transport, Foreign Affairs, Defense (2016-2018), Finance (2021-2022). Quit Defense in 2018 over a ceasefire with Hamas.",
  "יליד קישינב 1958; לשעבר מנכ\"ל הליכוד ומנכ\"ל משרד ראש הממשלה; מייסד המפלגה (1999); שר התשתיות, התחבורה, החוץ, הביטחון (2016-2018) והאוצר (2021-2022). התפטר ממשרד הביטחון ב-2018 במחאה על הפסקת אש עם חמאס."),
 ("Bureau du Premier ministre, vice-Premier ministre", "PM's Office, Deputy PM", "משרד ראש הממשלה, סגן ראש הממשלה",
  "Yoram Cohen", "יורם כהן", "Yashar", "Yashar", "ישר!",
  "Directeur du Shin Bet de 2011 à 2016, 34 ans dans le service. Premier mandat à la Knesset; aucune expérience ministérielle.",
  "Head of the Shin Bet 2011-2016, 34 years in the service. First term in the Knesset; no ministerial experience.",
  "ראש השב\"כ 2011-2016, 34 שנים בארגון. כהונה ראשונה בכנסת; ללא ניסיון ממשלתי."),
 ("Sécurité publique, vice-Premier ministre", "Public Security, Deputy PM", "הביטחון הלאומי, סגן ראש הממשלה",
  "Yair Golan", "יאיר גולן", "Démocrates", "The Democrats", "הדמוקרטים",
  "Général de réserve: chef du Commandement du Front intérieur, puis du Nord, adjoint au chef d'état-major jusqu'en 2018. Député depuis 2019, vice-ministre de l'Économie 2021-2022, chef des Démocrates. Propos très polémiques (analogie avec l'Allemagne des années 1930, colons).",
  "Reserve major general: head of Home Front Command, then Northern Command, deputy chief of staff until 2018. MK since 2019, deputy economy minister 2021-2022, leader of the Democrats. Highly controversial remarks (Germany-1930s analogy, settlers).",
  "אלוף במילואים: מפקד פיקוד העורף, אחר כך פיקוד הצפון, סגן הרמטכ\"ל עד 2018. חבר כנסת מ-2019, סגן שר הכלכלה 2021-2022, יו\"ר הדמוקרטים. אמירות שנויות במחלוקת (אנלוגיה לגרמניה של שנות ה-30, מתנחלים)."),
 ("Affaires étrangères", "Foreign Affairs", "שר החוץ",
  "Yair Lapid", "יאיר לפיד", "Yesh Atid", "Yesh Atid", "יש עתיד",
  "Ex-journaliste et présentateur TV; fondateur de Yesh Atid (2012); Finances 2013-2014; Affaires étrangères puis Premier ministre en 2022 (1er juillet-29 décembre); chef de l'opposition jusqu'en novembre 2026.",
  "Former journalist and TV host; founder of Yesh Atid (2012); Finance 2013-2014; Foreign Minister then Prime Minister in 2022 (July 1-December 29); opposition leader until November 2026.",
  "עיתונאי ומגיש טלוויזיה לשעבר; מייסד יש עתיד (2012); שר האוצר 2013-2014; שר החוץ ואחר כך ראש הממשלה ב-2022 (1 ביולי-29 בדצמבר); יו\"ר האופוזיציה עד נובמבר 2026."),
 ("Justice (à confirmer)", "Justice (to be confirmed)", "המשפטים (לאישור)",
  "Oded Forer", "עודד פורר", "Yisrael Beytenu", "Yisrael Beytenu", "ישראל ביתנו",
  "Né en 1977; ex-officier de marine, licence en droit (IDC Herzliya); conseiller de Limor Livnat; directeur général du ministère de l'Intégration (2013); député depuis 2015, ministre de l'Agriculture 2021-2022. Aucune carrière judiciaire.",
  "Born 1977; former navy officer, law degree (IDC Herzliya); adviser to Limor Livnat; director-general of the Aliyah ministry (2013); MK since 2015, agriculture minister 2021-2022. No judicial career.",
  "יליד 1977; קצין חיל הים לשעבר, תואר במשפטים (המרכז הבינתחומי); יועץ ללימור לבנת; מנכ\"ל משרד העלייה והקליטה (2013); חבר כנסת מ-2015, שר החקלאות 2021-2022. ללא קריירה משפטית."),
 ("Finances", "Finance", "שרת האוצר",
  "Liran Avishar Ben-Horin", "לירן אבישר בן-חורין", "Yashar", "Yashar", "ישר!",
  "Ex-officière d'infanterie, droit et gestion, LLM à New York; conseillère du procureur général Mazuz; PDG de Masa Israel (2013-2019); directrice générale du ministère des Communications (2020-2023). Première élue en 2026; pas de formation économique documentée.",
  "Former infantry officer, law and management degrees, LLM at NYU; adviser to Attorney General Mazuz; CEO of Masa Israel (2013-2019); director-general of the Communications Ministry (2020-2023). First elected in 2026; no documented economics training.",
  "קצינת חי\"ר לשעבר, משפטים וניהול, תואר שני בניו יורק; יועצת ליועץ המשפטי מזוז; מנכ\"לית מסע (2013-2019); מנכ\"לית משרד התקשורת (2020-2023). נבחרה לראשונה ב-2026; אין הכשרה כלכלית מתועדת."),
 ("Éducation", "Education", "שרת החינוך",
  "Adi Altschuler", "עדי אלטשולר", "Yashar", "Yashar", "ישר!",
  "Née en 1986; éducatrice et entrepreneure sociale: fondatrice de Krembo Wings, de Zikaron BaSalon et de l'association Inclu; ex-responsable de Google for Education en Israël. Première élue en 2026.",
  "Born 1986; educator and social entrepreneur: founder of Krembo Wings, Zikaron BaSalon and the Inclu association; former head of Google for Education in Israel. First elected in 2026.",
  "נולדה ב-1986; מחנכת ויזמית חברתית: מייסדת כנפיים של קרמבו, זיכרון בסלון ועמותת Inclu; לשעבר מנהלת Google for Education בישראל. נבחרה לראשונה ב-2026."),
 ("Économie et Industrie", "Economy and Industry", "שר הכלכלה והתעשייה",
  "Shaul Meridor", "שאול מרידור", "Yashar", "Yashar", "ישר!",
  "Économiste au Budget (dès 2002), directeur général du ministère de l'Énergie (2015-2017), directeur du Budget (2017-2020); démission après des désaccords avec Israël Katz. Première élection en 2026.",
  "Budget Division economist (from 2002), director-general of the Energy Ministry (2015-2017), Budget Director (2017-2020); resigned after clashes with Israel Katz. First election in 2026.",
  "כלכלן באגף התקציבים (מ-2002), מנכ\"ל משרד האנרגיה (2015-2017), הממונה על התקציבים (2017-2020); התפטר אחרי חילוקי דעות עם ישראל כ\"ץ. נבחר לראשונה ב-2026."),
 ("Énergie et Infrastructures", "Energy and Infrastructure", "שרת האנרגיה והתשתיות",
  "Orit Farkash-Hacohen", "אורית פרקש-הכהן", "Yashar", "Yashar", "ישר!",
  "Avocate; présidente de l'Autorité de l'électricité (2011-2015), limogée après avoir critiqué le monopole gazier; députée depuis 2019, ministre du Tourisme, de l'Action stratégique puis des Sciences (2020-2022).",
  "Lawyer; chair of the Electricity Authority (2011-2015), dismissed after criticizing the gas monopoly; MK since 2019, minister of Tourism, Strategic Affairs, then Science (2020-2022).",
  "עורכת דין; יו\"ר רשות החשמל (2011-2015), פוטרה אחרי שמתחה ביקורת על המונופול בגז; חברת כנסת מ-2019, שרת התיירות, שרת העבודה האסטרטגית ושרת המדע (2020-2022)."),
 ("Logement et Construction", "Housing and Construction", "שר הבינוי והשיכון",
  "Yitzhak Goldknopf", "יצחק גולדקנופף", "Judaïsme unifié de la Torah", "United Torah Judaism", "יהדות התורה",
  "Rabbin et chef d'entreprise (jardins d'enfants); chef d'Agoudat Israël 2022-2026; ministre du Logement de décembre 2022 à juin 2025 (démission sur la loi d'exemption de service). Vidéo polémique en mars 2025, avec excuses.",
  "Rabbi and businessman (kindergartens); head of Agudat Yisrael 2022-2026; housing minister December 2022 to June 2025 (resigned over the draft exemption bill). Controversial video in March 2025, with apology.",
  "רב ואיש עסקים (גני ילדים); יו\"ר אגודת ישראל 2022-2026; שר הבינוי והשיכון מדצמבר 2022 עד יוני 2025 (התפטר בגלל חוק פטור הגיוס). סרטון שנוי במחלוקת במרץ 2025, עם התנצלות."),
 ("Santé", "Health", "שר הבריאות",
  "Eitan Ginzburg", "איתן גינזבורג", "Yashar", "Yashar", "ישר!",
  "Né en Argentine en 1977; major de la police militaire, droit; maire par intérim de Raanana (2018); député depuis 2019, ministre des Communications (2021). Aucune expérience de santé documentée.",
  "Born in Argentina in 1977; military police major, law degree; acting mayor of Raanana (2018); MK since 2019, communications minister (2021). No documented health-sector experience.",
  "יליד ארגנטינה 1977; רב-סרן במשטרה הצבאית, משפטים; ראש עיריית רעננה בפועל (2018); חבר כנסת מ-2019, שר התקשורת (2021). אין ניסיון מתועד בתחום הבריאות."),
 ("Transports et Sécurité routière", "Transport and Road Safety", "שרת התחבורה והבטיחות בדרכים",
  "Keren Terner", "קרן טרנר", "Yashar", "Yashar", "ישר!",
  "Directrice générale du ministère des Transports (2016-2020) puis, quelques mois, des Finances (2020, démission); secteur privé ensuite. Première députée en 2026. Profil technocratique adapté au poste.",
  "Director-general of the Transport Ministry (2016-2020) then, for a few months, of the Finance Ministry (2020, resigned); private sector afterwards. First-term MK in 2026. A technocratic profile suited to the post.",
  "מנכ\"לית משרד התחבורה (2016-2020) ואחר כך, לכמה חודשים, מנכ\"לית משרד האוצר (2020, התפטרה); אחר כך במגזר הפרטי. חברת כנסת מ-2026. פרופיל טכנוקרטי המתאים לתפקיד."),
 ("Travail et Affaires sociales (à confirmer)", "Labor and Social Affairs (to be confirmed)", "העבודה והרווחה (לאישור)",
  "Naama Lazimi", "נעמה לזימי", "Démocrates", "The Democrats", "הדמוקרטים",
  "Née en 1986; ex-conseillère de Shelly Yachimovich, élue municipale de Haïfa (2018-2021); députée depuis 2021; auteure de lois sur le salaire minimum. Première responsabilité ministérielle.",
  "Born 1986; former adviser to Shelly Yachimovich, Haifa city councillor (2018-2021); MK since 2021; author of minimum-wage bills. First ministerial post.",
  "נולדה ב-1986; יועצת לשעבר לשלי יחימוביץ', חברת מועצת העיר חיפה (2018-2021); חברת כנסת מ-2021; יזמה חוקי שכר מינימום. תפקיד שרתי ראשון."),
 ("Protection de l'environnement", "Environmental Protection", "השר להגנת הסביבה",
  "Noam Tibon", "נועם תיבון", "Yesh Atid", "Yesh Atid", "יש עתיד",
  "Général de réserve (a quitté l'armée en 2015), PDG d'une société technologique, master de Harvard. Première élection en 2026; aucune compétence environnementale documentée.",
  "Reserve major general (left the army in 2015), CEO of a tech firm, Harvard MPA. First election in 2026; no documented environmental expertise.",
  "אלוף במילואים (פרש מצה\"ל ב-2015), מנכ\"ל חברת טכנולוגיה, תואר שני מהרווארד. נבחר לראשונה ב-2026; אין מומחיות מתועדת בתחום הסביבה."),
 ("Innovation, Sciences et Technologie", "Innovation, Science and Technology", "שרת החדשנות, המדע והטכנולוגיה",
  "Tair Ifergan", "טאיר יפרגן", "Yashar", "Yashar", "ישר!",
  "Née en 1979 à Ramla; haute fonctionnaire (ministère de l'Économie, directrice générale de l'Administration du travail 2022-2023), master en politiques publiques. Première élue en 2026; aucune expérience en R&D documentée.",
  "Born 1979 in Ramla; senior civil servant (Economy Ministry, director-general of the Labor Administration 2022-2023), master's in public policy. First elected in 2026; no documented R&D experience.",
  "נולדה ב-1979 ברמלה; פקידה בכירה (משרד הכלכלה, מנהלת מנהל עבודה 2022-2023), תואר שני במדיניות ציבורית. נבחרה לראשונה ב-2026; אין ניסיון מתועד במחקר ופיתוח."),
 ("Alyah, Intégration et Diaspora", "Aliyah, Integration and Diaspora", "העלייה והקליטה והתפוצות",
  "Alex Kushnir", "אלכס קושניר", "Yisrael Beytenu", "Yisrael Beytenu", "ישראל ביתנו",
  "Né en Ukraine soviétique en 1978; ex-commandant de compagnie à Givati, agent du Shin Bet, cadre dans l'énergie; directeur général du ministère de l'Alyah en 2016; député depuis 2019.",
  "Born in the Soviet Ukraine in 1978; former Givati company commander, Shin Bet officer, energy-sector executive; director-general of the Aliyah Ministry in 2016; MK since 2019.",
  "יליד אוקראינה הסובייטית 1978; מפקד פלוגה בגבעתי, איש שב\"כ, מנהל בענף האנרגיה; מנכ\"ל משרד העלייה והקליטה ב-2016; חבר כנסת מ-2019."),
 ("Communications", "Communications", "שרת התקשורת",
  "Efrat Rayten", "אפרת רייטן", "Démocrates", "The Democrats", "הדמוקרטים",
  "Ex-actrice et présentatrice TV, puis avocate (associée dans un grand cabinet); députée depuis 2021 (Travaillistes puis Démocrates). Première responsabilité ministérielle.",
  "Former actress and TV presenter, then lawyer (partner at a major firm); MK since 2021 (Labor, then the Democrats). First ministerial post.",
  "שחקנית ומגישת טלוויזיה לשעבר, אחר כך עורכת דין (שותפה במשרד גדול); חברת כנסת מ-2021 (העבודה, אחר כך הדמוקרטים). תפקיד שרתי ראשון."),
 ("Culture et Sports", "Culture and Sports", "שר התרבות והספורט",
  "Gilad Kariv", "גלעד קריב", "Démocrates", "The Democrats", "הדמוקרטים",
  "Rabbin réformé et avocat, ex-officier du renseignement militaire; directeur du mouvement réformé jusqu'en 2021; député depuis 2021. Aucune expérience culturelle ou sportive documentée.",
  "Reform rabbi and lawyer, former military intelligence officer; head of the Reform movement until 2021; MK since 2021. No documented cultural or sports experience.",
  "רב רפורמי ועורך דין, קצין מודיעין לשעבר; ראש התנועה הרפורמית עד 2021; חבר כנסת מ-2021. אין ניסיון מתועד בתרבות או בספורט."),
 ("Agriculture et Sécurité alimentaire", "Agriculture and Food Security", "שר החקלאות והביטחון התזונתי",
  "Elazar Stern", "אלעזר שטרן", "Yashar", "Yashar", "ישר!",
  "Général de réserve, ex-chef de la Direction du personnel de Tsahal (2004-2008); député depuis 2013 (Hatnua, Yesh Atid, Yashar); ministre du Renseignement 2021-2022. Critiqué en 2021 pour le traitement de plaintes de harcèlement.",
  "Reserve major general, former head of the IDF Personnel Directorate (2004-2008); MK since 2013 (Hatnua, Yesh Atid, Yashar); intelligence minister 2021-2022. Criticized in 2021 over the handling of harassment complaints.",
  "אלוף במילואים, ראש אגף כוח אדם בצה\"ל (2004-2008); חבר כנסת מ-2013 (התנועה, יש עתיד, ישר!); שר המודיעין 2021-2022. ספג ביקורת ב-2021 על הטיפול בתלונות הטרדה."),
 ("Tourisme, liaison gouvernement-Knesset", "Tourism, Government-Knesset Liaison", "התיירות, הקשר ממשלה-כנסת",
  "Meirav Ben-Ari", "מירב בן-ארי", "Yesh Atid", "Yesh Atid", "יש עתיד",
  "Ex-officière d'éducation (Golani), droit et MBA, élue municipale de Tel Aviv; députée depuis 2015 (Kulanu puis Yesh Atid); première femme à présider la commission de sécurité nationale (2021).",
  "Former Golani education officer, law and MBA, Tel Aviv city councillor; MK since 2015 (Kulanu, then Yesh Atid); first woman to chair the National Security Committee (2021).",
  "קצינת חינוך בגולני לשעבר, משפטים ו-MBA, חברת מועצת העיר תל אביב; חברת כנסת מ-2015 (כולנו, אחר כך יש עתיד); האישה הראשונה שעמדה בראש הוועדה לביטחון לאומי (2021)."),
 ("Patrimoine, Résilience nationale et Cohésion sociale", "Heritage, National Resilience and Social Cohesion", "המורשת, החוסן הלאומי והלכידות החברתית",
  "Shira Shapira", "שירה שפירא", "Yashar", "Yashar", "ישר!",
  "Architecte-urbaniste; ex-directrice générale adjointe du ministère du Patrimoine (démission en juin 2026); mère d'Aner Shapira, tué le 7 octobre 2023. Première élue en 2026.",
  "Architect and urban planner; former deputy director-general of the Heritage Ministry (resigned June 2026); mother of Aner Shapira, killed on October 7, 2023. First elected in 2026.",
  "אדריכלית ומתכננת ערים; סגנית מנכ\"ל משרד המורשת לשעבר (התפטרה ביוני 2026); אמו של אנר שפירא, שנהרג ב-7 באוקטובר 2023. נבחרה לראשונה ב-2026."),
 ("Jérusalem, Néguev, Galilée et Tradition juive (à confirmer)", "Jerusalem, Negev, Galilee and Jewish Heritage (to be confirmed)", "ירושלים, הנגב, הגליל ומורשת ישראל (לאישור)",
  "Meir Porush", "מאיר פרוש", "Judaïsme unifié de la Torah", "United Torah Judaism", "יהדות התורה",
  "Député depuis 1996; ministre des Affaires de Jérusalem et de la Tradition juive (2023-2025), plusieurs fois vice-ministre; conseiller municipal de Jérusalem pendant 13 ans. Selon le Times of Israel, il aurait voté contre le gouvernement.",
  "MK since 1996; minister for Jerusalem and Jewish Heritage (2023-2025), several times deputy minister; Jerusalem city councillor for 13 years. According to the Times of Israel, he voted against the government.",
  "חבר כנסת מ-1996; שר ירושלים ומורשת ישראל (2023-2025), כמה פעמים סגן שר; חבר מועצת העיר ירושלים 13 שנה. לפי טיימס אוף ישראל, הצביע נגד הממשלה."),
 ("Missions nationales (Bureau du Premier ministre)", "National Missions (PM's Office)", "משימות לאומיות (משרד ראש הממשלה)",
  "Oshrat Gani Gonen", "אושרת גני גונן", "Yashar", "Yashar", "ישר!",
  "Éducatrice; première femme à présider le conseil régional Drom HaSharon (2018-2026); élue en 2026. Gestion locale, pas d'expérience nationale.",
  "Educator; first woman to head the Drom HaSharon Regional Council (2018-2026); elected in 2026. Local government experience, none at national level.",
  "מחנכת; האישה הראשונה שעמדה בראש המועצה האזורית דרום השרון (2018-2026); נבחרה ב-2026. ניסיון בשלטון המקומי, לא ברמה הארצית."),
 ("Bureau du Premier ministre (sans portefeuille)", "PM's Office (without portfolio)", "משרד ראש הממשלה (שר בלי תיק)",
  "Eliakim Stark", "אליקים שטרק", "Judaïsme unifié de la Torah", "United Torah Judaism", "יהדות התורה",
  "Né à Anvers en 1991, formé dans les yeshivot (Belz, Mir); représentant du courant Belz, élu en 2026. Aucune expérience professionnelle ou ministérielle documentée. Selon le Times of Israel, il aurait voté contre le gouvernement.",
  "Born in Antwerp in 1991, trained in yeshivas (Belz, Mir); representative of the Belz movement, elected in 2026. No documented professional or ministerial experience. According to the Times of Israel, he voted against the government.",
  "נולד באנטוורפן ב-1991, למד בישיבות (בעלז, מיר); נציג חסידות בעלז, נבחר ב-2026. אין ניסיון מקצועי או ממשלתי מתועד. לפי טיימס אוף ישראל, הצביע נגד הממשלה."),
]

HEAD = {
 'fr': ("Poste", "Ministre (parti)", "Parcours"),
 'en': ("Post", "Minister (party)", "Background"),
 'he': ("תפקיד", "שר/ה (מפלגה)", "קורות חיים"),
}


def esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def build(lang):
    k = {'fr': 0, 'en': 1, 'he': 2}[lang]
    h = HEAD[lang]
    td = 'style="padding:7px 8px;border-bottom:1px solid rgba(240,192,64,.18);vertical-align:top;"'
    out = ['<div class="gov-wrap" style="overflow-x:auto;margin:6px 0 18px;">',
           '<table class="gov-table" style="width:100%;border-collapse:collapse;font-size:12.5px;line-height:1.5;">',
           '<thead><tr>' + ''.join('<th style="text-align:start;padding:7px 8px;border-bottom:2px solid #f0c040;color:#f0c040;">%s</th>' % esc(x) for x in h) + '</tr></thead>',
           '<tbody>']
    for r in ROWS:
        poste = r[k]
        nom = r[3] if lang != 'he' else r[4]
        parti = r[5 + k]
        cv = r[8 + k]
        out.append('<tr><td %s>%s</td><td %s><strong>%s</strong><br>%s</td><td %s>%s</td></tr>' % (td, esc(poste), td, esc(nom), esc(parti), td, esc(cv)))
    out += ['</tbody>', '</table>', '</div>']
    return '\n'.join(out)


if __name__ == '__main__':
    lang = sys.argv[sys.argv.index('--lang') + 1] if '--lang' in sys.argv else 'fr'
    print(build(lang))

