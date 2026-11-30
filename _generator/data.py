"""All facts for the Sermons Law demo. Sources noted inline (see ../notes.md)."""
import json
from pathlib import Path
_G=Path(__file__).parent
NAME='Sermons Law, PLLC'; SHORT='Sermons Law'
TAGLINE='Passion and Dependability'                      # logo + site header
HERO_LINE='Helping you be there for the ones that matter most.'   # sermonsfirm.com home
BASE='https://rgwebd.github.io/sermonslaw-demo/'
SITE='https://sermonsfirm.com'
PHONE='(904) 541-6492'; TEL='tel:+19045416492'            # Google listing + site "(OP)" = Orange Park main office
PHONE2='(904) 738-7207'; TEL2='tel:+19047387207'          # site "(Jax)" San Marco office
EMAIL='info@sermonsfirm.com'
ADDR1='1543 Kingsley Ave, Suite 18-B'; CITY='Orange Park'; REGION='FL'; ZIP='32073'
ADDR_G='1543 Kingsley Ave #18b, Orange Park, FL 32073'    # Google formatting
LAT=30.1654067; LNG=-81.7279098
JAX_ADDR='1844 Atlantic Blvd'; JAX_CITY='Jacksonville'; JAX_ZIP='32207'   # contact page "San Marco Office"
GMAPS='https://maps.app.goo.gl/mbuVSt2hzqHfA8dr6'
RATING='4.9'; RCOUNT=196
HOURS=[(1,'Monday','8:30 AM – 5 PM'),(2,'Tuesday','8:30 AM – 5 PM'),(3,'Wednesday','8:30 AM – 5 PM'),(4,'Thursday','8:30 AM – 5 PM'),(5,'Friday','8:30 AM – 5 PM'),(6,'Saturday','Closed'),(0,'Sunday','Closed')]
SOCIAL=[('fb','Facebook','https://www.facebook.com/SermonsLaw'),('ig','Instagram','https://www.instagram.com/sermonslaw/'),('yt','YouTube','https://www.youtube.com/@sermonslaw'),('tt','TikTok','https://www.tiktok.com/@sermonslaw'),('tw','X (Twitter)','https://twitter.com/SermonsLaw')]
PAY=[('Pay Invoice','https://app.clio.com/link/AZWqn4XpKcKe','Use this link if you have received an invoice or bill and need to make a payment. If you are not sure of the type of payment, but know a payment needs to be made, use the other payment link on this page.'),
     ('Pay Retainer','https://app.clio.com/link/7wgkRW3YeNFJ','Use this link if you are providing payment to cover money the Firm will use to pay expenses on your behalf or money needed to pay future fees and expenses not yet billed to you. If you are unsure which link to use, this is the best choice.')]
PAY_INTRO='Sermons Law thanks you for allowing us to provide you with excellent service. On this page, you can make payments for invoices that you have received, or pay funds towards future expenses and fees.'
ABOUT='Sermons Law, PLLC is a multi-practice law firm focusing on the areas of family law, probate and trusts, and general civil litigation. Our divorce lawyers, probate lawyers, and guardianship lawyers help clients throughout Jacksonville, Orange Park, St. Augustine, Green Cove Springs, Yulee, and surrounding areas to protect their families by offering solutions to a wide variety of legal issues ranging from family and marital law to civil disputes and probate administration.'
ABOUT2='Our injury and probate practices span throughout the State of Florida. The goal is simple: superior service and advocacy on behalf of each client.'
CITIES=['Jacksonville','Orange Park','St. Augustine','Green Cove Springs','Yulee']
SERVICE_AREA='Florida and Nationwide'                     # contact page "Service Area"
WHY_H='Our People Make the Difference'
WHY='We pride ourselves on each client feeling like he or she matters. We know that by the time a client needs our help, the level of stress has probably reached a boiling point. With us, it’s not just another case… it’s your life, and you matter to us. Saving the world one client at a time, our mission is to help you make sense of the legal process and do it well.'
WHY_END='We look forward to providing you with 5-star service.'
TEAM_INTRO='Our team of passionate advocates and support staff approaches each case with a village mentality. While serving clients in a variety of practice areas, teamwork and unique insights from our attorneys, with their different experiences and backgrounds, often bring a unique and creative approach to any legal issue.'
MATTERS=4482   # home page counter "Matters Handled" (bricks counter countTo 4482)
SITE_FAQ=[('How long will it take to handle my case?','The fastest way for cases to be handled is for the people involved to reach an agreement. Sometimes, agreements and settlements can be reached quickly, while other cases can take much longer. If a trial is needed, cases can sometimes take a lot of time to be resolved.'),
          ('What are your fees?','Fees vary widely and depend on the type of legal issue and the time needed to fully handle the matter.')]
# --- people: current roster on /attorney-and-staff-profiles/ (order as listed). Bios verbatim from each profile page.
TEAM=[
 dict(slug='markus',name='Markus A. Sermons, Esq.',short='Markus Sermons',role='Attorney',photo='markus',bio=[
  'Markus is a friendly, people-loving litigation attorney focusing on Probate Administration, Trust Litigation, Estate Planning, and general Civil Litigation. Prior to starting Sermons Law, he spent several years in public service and private practice. He has extensive courtroom experience and the know-how to get things done.',
  'Additionally, Mr. Sermons worked with Court Administration, where he was a Staff Attorney in the Probate Division. As Staff Attorney in the Probate Division, he worked closely with the Honorable Peter L. Dearing on hundreds of cases.',
  'Attorney Sermons has a passion for people and a genuine desire to help. He enjoys using his experience to help clients solve legal issues efficiently and effectively using critical problem-solving techniques and a level of dedication that stems from an authentic concern for the well-being of clients.'],
  focus=['Probate Administration','Trust Litigation','Estate Planning','Civil Litigation']),
 dict(slug='kyle',name='Kyle J. Marcil, Esq.',short='Kyle Marcil',role='Attorney',photo='kyle',bio=[
  'Kyle grew up in Jacksonville, Florida, and graduated from Paxon School for Advanced Studies. Being the product of a Jacksonville upbringing gives him a sense of community that drives Kyle to help those located in and around our local area. After high school, he attended Florida A&M University, where he received multiple degrees, including a B.S. in Journalism.',
  'Kyle’s passion for journalism and storytelling have been a major asset to the many clients he has advocated for at trials to persuasively move decision-makers to his client’s point of view.',
  'Prior to attending law school, Kyle taught at Ribault High School in Jacksonville for several years. He then attended FAMU College of Law where he graduated Cum Laude. In law school, he was awarded the FAMU All-Stars Scholarship and was selected as a member of the FAMU Law Review.',
  'Kyle also participated in the FAMU College of Law Criminal Defense and Mediation Clinics, in addition to internships with the United States Citizenship and Immigration Services; Lowndes, Drosdick, Doster, Kantor, & Reed; and Crews & Pesquera.'],focus=[]),
 dict(slug='jahlysa',name='Jahlysa S. Jenkins, Esq.',short='Jahlysa Jenkins',role='Attorney',photo='jahlysa',bio=[
  'Jahlysa is an experienced litigator that began her career protecting the citizens of Jacksonville, Florida as a prosecutor with the Fourth Judicial Circuit State Attorney’s Office. She honed her advocacy skills in a high-stakes environment where she learned the importance of effectively presenting cases to a judge and jury.',
  'After transitioning to the private sector, Jahlysa worked to protect creditors’ rights and served as lead counsel in law suits filed to recover money owed. Throughout her career, Jahlysa has been known as a compassionate attorney who believes in doing the right thing. She advocates for individuals and families during some of their most critical times in life. Jahlysa handles Family Law, Estate Planning, Civil Litigation and Probate cases.',
  'Originally from “The Biggest Little City in the World” Reno, Nevada, Jahlysa graduated from the University of Nevada with a Bachelor of Arts degree, dual majoring in Psychology and Communication Studies. She then graduated from Florida Coastal School of Law where she participated in the Moot Court and Mock Trial programs.',
  'Jahlysa loves spending time with her husband and children traveling the world.'],focus=['Family Law','Estate Planning','Civil Litigation','Probate']),
 dict(slug='sarah',name='Sarah M. Moses, Esq.',short='Sarah Moses',role='Attorney',photo=None,bio=[
  'Originally from Charleston, West Virginia, Sarah has proudly called Florida home since 2016 and has since built a diverse academic and professional background that supports a well-rounded legal practice.',
  'Sarah earned a Bachelor’s Degree in Marketing from the Muma College of Business at the University of South Florida in 2019, where she developed strong communication and problem-solving skills. These skills now play an important role in how she connects with clients and navigates complex legal issues.',
  'Sarah later obtained her Juris Doctor from Nova Southeastern University Shepard Broad College of Law. During law school, Sarah developed experience in contracts as well as animal law, an area that reflects her longstanding love for animals and passion for advocacy.',
  'Outside the office, she volunteers with local animal rescues and shelters whenever possible. Her dog, Ollie, is her pride and joy and a constant reminder of why she values compassion both in and out of her practice.',
  'Sarah is driven by a desire to help individuals and deliver high quality legal representation to clients in Orange Park, Jacksonville, and the surrounding areas.'],focus=[]),
 dict(slug='monica',name='Monica A. Ray',short='Monica Ray',role='Paralegal',photo='monica',bio=[
  'Monica is an accomplished paralegal with five years of experience specializing in civil and family law. At Sermons Law, she plays a crucial role in supporting attorneys by managing case files, conducting thorough legal research, drafting legal documents, and ensuring the efficient progression of legal proceedings. Additionally, as a certified notary public, Monica is entrusted with the important task of authenticating legal documents and providing critical support throughout various legal processes.',
  'Monica is committed to providing exceptional legal support to the citizens of North Florida. She takes great pride in her work and finds fulfillment in helping individuals navigate their legal challenges. Her attention to detail, positive attitude, and passion for the job make her a trusted and valued member of the team.',
  'Originally from a small town in Rhode Island, Monica moved to Florida to complete her education at Nease High School, where she graduated with top honors. Now, Monica enjoys spending time with her family and hiking the Florida trails.'],focus=[]),
 dict(slug='maria',name='Maria A. Stewart',short='Maria Stewart',role='Paralegal',photo='maria',bio=[
  'As a paralegal, Maria focuses her attention on assisting our probate attorneys and estate planning attorneys serve the needs of our clients throughout the state of Florida. Maria is a Jacksonville area native, but later moved to Orange Park at the age of seven (7).',
  'She is a graduate of St. Johns River Community College, having received her degree in Office Systems Technology. Maria joined Sermons Law in 2020 and came to us with a plethora of experience in various fields, where she always used her love of helping people to fuel a high level of performance and customer service.',
  'She has a passion for helping clients navigate through the probate process. She is also a certified Notary Public.'],focus=[]),
 dict(slug='trevion',name='Trevion O. Sermons',short='Trevion Sermons',role='Legal Assistant',photo='trevion',bio=[],focus=[]),
 dict(slug='tina',name='Tina M. Sermons',short='Tina Sermons',role='Business and Client Services Manager',photo=None,bio=[],focus=[]),
]
# --- practice areas. Names/order = home page "Areas of Focus". Groups + paragraphs = /practice-areas/. Matter lists = their 2024 practice-areas page (Wayback 2024-03-01).
GROUPS=[
 ('estates','Probate, Trusts, and Estates',['We help familes prepare for the aftermath of their families losing them after their passing through estate planning that makes things easier for their loved ones. And when the time comes, we help guide your loved ones through the probate process so that you can focus on grieving.','When appropriate for an individual’ needs, we can even help create estate plans that avoid the probate pocess alltogether.']),
 ('family','Divorce, Support, Custody, and Family',['Our Family Law division handles an array of common family law issues, including Divorce, Timesharing, Child Custody, Child Support, Alimony, and Equitable Distribution.','We help both mothers and fathers through what we know are very emotional times. We help help keep the focus on the best interests of the children, which is the number one most important thing in any family law case, whether we dealing with a Paternity or a Divorce case.']),
 ('civil','Injury, Litigation, and Dispute Resolution',['When you’e injured in an auto accident, or find your civil in a civil dispute with someone where your rights need to be protected, we can help.']),
]
# their own text has typos; display copies are lightly corrected in GROUPS_DISPLAY (spelling only, meaning unchanged) — see notes.
GROUPS_DISPLAY={
 'estates':['We help families prepare for the aftermath of their passing through estate planning that makes things easier for their loved ones. And when the time comes, we help guide your loved ones through the probate process so that you can focus on grieving.','When appropriate for an individual’s needs, we can even help create estate plans that avoid the probate process altogether.'],
 'family':['Our Family Law division handles an array of common family law issues, including Divorce, Timesharing, Child Custody, Child Support, Alimony, and Equitable Distribution.','We help both mothers and fathers through what we know are very emotional times. We help keep the focus on the best interests of the children, which is the number one most important thing in any family law case, whether we are dealing with a Paternity or a Divorce case.'],
 'civil':['When you’re injured in an auto accident, or find yourself in a civil dispute with someone where your rights need to be protected, we can help.'],
}
AREAS=[ # slug, name, group, icon, matters(2024 list)
 ('probate','Probate','estates','scroll',['Probate Administration','Formal Administration','Summary Administration','Disposition Without Administration','Trust Administration']),
 ('estate-planning','Wills, Trusts, and Estate Planning','estates','pen',['Wills','Revocable Trusts','Irrevocable Trusts','Power of Attorney','Designation of Healthcare Surrogates','Living Wills','HIPAA Releases','Qualified Income Trusts','Quit Claim Deeds','Enhanced Life Estate Deeds']),
 ('guardianship','Guardianship and Elder Law','estates','hands',['Guardianship','Guardianship Disputes']),
 ('litigation','Litigation and Dispute Resolution','civil','scales',['Civil Litigation','Breach of Contract','Will Contests','Trust Disputes','Breach of Fiduciary Duty','Failure to Inform and Account']),
 ('injury','Accidents and Injury','civil','car',['Personal Injury','Wrongful Death','Premises Liability']),
 ('divorce','Divorce and Family','family','home',['Divorce','Paternity','Equitable Distribution','Modifications','Injunctions for Protection','Domestication of Foreign Decrees','Name Change']),
 ('custody','Adoption and Child Custody','family','kids',['Stepparent Adoption','Parenting Plans','Custody Disputes','Temporary Custody by Extended Family Members']),
 ('support','Child Support and Alimony','family','coins',['Child Support','Department of Revenue Child Support','Alimony']),
]
TOPICS=['Accident and Injury','Civil Dispute','Guardianship','Probate','Will, Trusts, and Estate Planning','Will Contests and Trust Disputes','Divorce and Alimony','Timesharing, Custody, Visitation, and Parenting Plans','Child Support','Adoption','Name Change','Traffic Offenses','Family Law']  # their consultation form
FINDER=[ # situation, area slug or None, topic
 ('Someone in my family passed away','probate','Probate'),
 ('I want to plan ahead for my family','estate-planning','Will, Trusts, and Estate Planning'),
 ('A parent can no longer manage their affairs','guardianship','Guardianship'),
 ('There’s a disagreement over a will or trust','litigation','Will Contests and Trust Disputes'),
 ('I’m thinking about divorce','divorce','Divorce and Alimony'),
 ('We need a parenting plan or custody help','custody','Timesharing, Custody, Visitation, and Parenting Plans'),
 ('I have child support or alimony questions','support','Child Support'),
 ('We’d like to adopt','custody','Adoption'),
 ('I was hurt in an accident','injury','Accident and Injury'),
 ('I’m in a civil dispute','litigation','Civil Dispute'),
 ('I want to change my name','divorce','Name Change'),
 ('I have a traffic matter',None,'Traffic Offenses'),
]
# --- probate guide: every fact from /practice-areas/probate-estates-administration/
PROBATE_INTRO='When someone passes away in Florida, their estate often needs to go through a court‑supervised process known as probate. Probate ensures that the person’s assets are properly identified, their debts are addressed, and whatever remains is distributed to the rightful beneficiaries. Although the process may seem intimidating, understanding the basics can make it far more manageable.'
OPENERS=['Beneficiaries','Creditors','The person named as personal representative in the will','Anyone reasonably affected by the outcome of the estate']
PROBATE_GOALS=['Locate and distribute assets to the individuals entitled to receive them','Identify and notify creditors, giving them an opportunity to file claims']
PROBATE_SUMMARY='Probate is a structured process designed to protect both beneficiaries and creditors while ensuring the decedent’s affairs are properly handled. Whether an estate requires formal administration or qualifies for summary administration, understanding the steps involved can make the experience far less stressful.'
# --- awards (Google listing photos; 2023 plaque text read from photo)
AWARDS=[('badge-2023','2023 Best of Clay','Clay Today · Civil Attorney category, First Place Winner: Markus Sermons (as printed on the plaque)'),
        ('badge-2024','2024 Best of Clay','Clay Today · badge shown on their Google listing')]
# --- reviews: verbatim. G = Google listing (5 stars recorded in notes); T = Google reviews shown on their site (stars not recorded); S = testimonial on their home page
REVIEWS=[
 ('Callie W.','G','Mr.Sermons made my legal process so easy! All things were explained in plain terms. I always understood what was being done and he made the entire process clean and easy! Highly recommend!'),
 ('Michelle N.','T','Just wanted to say thank you to Sermons Law, PLLC for representing us and guiding us through each step of an Estate Probate Process. Everyone from your team was professional, courteous, and just a pleasure to work with. I hope we never have to go through this process ever again but if we do you will be getting a call. Thanks again Darren and Michelle'),
 ('Darlene H.','G','I cannot say enough about this firm & their staff . Monica, was freaking amazing, friendly,  efficient., compassionate, my go to girl. Jahlysa, our estate attorney, highly recommend.  Got us through our difficult time with compassion, professionalism.  She even recommended a sea food place near by, excellent!'),
 ('James S.','G','Mr. Marcil handled my case in a very professional and a very caring way. He made a very difficult time easier for me to bear.'),
 ('Steven B.','T','I had a great experience working with Sermons Law.They were professional, knowledgeable, attentive, and dedicated to helping me throughout the process. They took the time to answer my questions, explain everything clearly, and make sure I felt supported every step of the way. I truly appreciate their hard work, patience, and commitment to my case. I highly recommend their services to anyone looking for a trustworthy and reliable attorney!'),
 ('Mayra C.','G','We were extremely pleased with the great service received from Sermons Law. Our attorney, Jahlysa Jenkins, and her staff were very helpful in getting our Wills and Ladybird Deed done in a timely manner.'),
 ('Beverly R.','G','My experience with Sermons law firm was very nice they were very professional and knowledgeable in probate they really helped my mother and for that we would like to say thank u and  if anyone out there is in need of a good attorney I highly recommend them.'),
 ('Yamese C.','T','I am incredibly grateful for the professionalism, compassion, and guidance I received throughout the probate process following my mother’s passing. What could have been an even more overwhelming and emotional experience was handled with patience, care, and attention to detail. The support I received went beyond simply getting everything squared away legally. Having someone knowledgeable and dependable guide me through the process allowed me to finally close a very difficult chapter and begin finding a sense of closure after losing my mother. I truly appreciate the professionalism, responsiveness, and compassion shown to me during such a personal time. I would highly recommend this attorney to anyone needing knowledgeable legal guidance delivered with genuine care and understanding.'),
 ('Daryl B.','T','They handled my divorce for me. I was really pleased with there service. I was able to call when I had questions , they always got back to me within 24 hours of my call but the majority of the time someone answered the phone and assisted me. I also feel that there pricing was fair. I have nothing bad to say about Sermon\'s Law , Just praises. I highly recommend them.'),
 ('Ida W.','G','Extremely professional and gets the process done! This firm keeps you informed and are on top of the case. I am so blessed to have been referred to this firm .\nThank you all so much!'),
 ('Robert L.','G','Sermon\'s law, Kyle  was great. Family lawyer helped me threw the steps needed.  Too move forward an protect my back.  Highly recommend.  Thank you team.'),
 ('Kia C.','S','I was referred to Sermons Law firm by another trusted attorney who did not handle probate cases. Within the first few minutes of our initial consult with Mr. Sermons, it was very clear that we had called the right law firm. Mr. Sermons was readily able to adequately address our concerns and questions with given sensitivities to our unique situation. Our case was resolved satisfyingly efficiently and handled with the utmost care. We are forever grateful!'),
 ('Jeremy M.','T','Great Law Firm. Would Recommend!'),
]
DISCLAIMER='The hiring of a lawyer is an important decision that should not be based solely upon advertisements. This website is for general information and is not legal advice; contacting us does not create an attorney-client relationship.'
PHOTOS=json.load(open(_G/'photos.json'))
