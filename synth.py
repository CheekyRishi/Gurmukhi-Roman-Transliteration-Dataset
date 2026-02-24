
import json
import os
import random
import re
from collections import Counter
from itertools import product
from typing import List, Tuple

random.seed(42)
OUT_DIR = "master_output"
os.makedirs(OUT_DIR, exist_ok=True)

# ─────────────────────────────────────────────────────────────────────────────
# 1. SEED PAIRS
# ─────────────────────────────────────────────────────────────────────────────

SEEDS: List[Tuple[str, str, str]] = [
    # everyday
    ("ਤੁਸੀਂ ਕਿਵੇਂ ਹੋ?", "Tusi kiven ho?", "everyday"),
    ("ਮੈਂ ਠੀਕ ਹਾਂ, ਧੰਨਵਾਦ।", "Main theek haan, dhannvaad.", "everyday"),
    ("ਤੁਹਾਡਾ ਨਾਂ ਕੀ ਹੈ?", "Tuhada naam ki hai?", "everyday"),
    ("ਮੇਰਾ ਨਾਂ ਹਰਪ੍ਰੀਤ ਹੈ।", "Mera naam Harpreet hai.", "everyday"),
    ("ਕੀ ਤੁਸੀਂ ਚਾਹ ਪੀਓਗੇ?", "Ki tusi chah peoge?", "everyday"),
    ("ਹਾਂ, ਜ਼ਰੂਰ।", "Haan, zaroor.", "everyday"),
    ("ਅੱਜ ਮੌਸਮ ਬਹੁਤ ਵਧੀਆ ਹੈ।", "Ajj mausam bahut vadhia hai.", "everyday"),
    ("ਬਾਜ਼ਾਰ ਤੋਂ ਕੁਝ ਸਬਜ਼ੀ ਲੈ ਆਓ।", "Baazaar ton kujh sabzi lai aao.", "everyday"),
    ("ਬੱਚੇ ਸਕੂਲ ਗਏ ਹਨ।", "Bachche school gaye han.", "everyday"),
    ("ਰਾਤ ਦਾ ਖਾਣਾ ਕੀ ਬਣਾਵਾਂ?", "Raat da khaana ki banaawaan?", "everyday"),
    ("ਮੈਨੂੰ ਕੰਮ ਤੇ ਦੇਰ ਹੋ ਗਈ।", "Mainu kamm te der ho gayi.", "everyday"),
    ("ਫ਼ੋਨ ਕਿੱਥੇ ਰੱਖਿਆ ਹੈ?", "Phone kithe rakhia hai?", "everyday"),
    ("ਉਹ ਕੱਲ੍ਹ ਆਵੇਗਾ।", "Oh kallh aavega.", "everyday"),
    ("ਥੋੜਾ ਪਾਣੀ ਦੇ ਦਿਓ।", "Thodda paani de dio.", "everyday"),
    ("ਮੈਂ ਬਹੁਤ ਥੱਕਿਆ ਹੋਇਆ ਹਾਂ।", "Main bahut thakia hoia haan.", "everyday"),
    ("ਗੱਡੀ ਦੀ ਟੈਂਕੀ ਭਰ ਦਿਓ।", "Gaddi di tanki bhar dio.", "everyday"),
    ("ਅੱਜ ਕਿਹੜਾ ਦਿਨ ਹੈ?", "Ajj kihra din hai?", "everyday"),
    ("ਸੋਮਵਾਰ ਹੈ।", "Somvaar hai.", "everyday"),
    ("ਬਾਹਰ ਬਹੁਤ ਠੰਡ ਹੈ।", "Bahar bahut thand hai.", "everyday"),
    ("ਕੋਟ ਪਾ ਕੇ ਜਾਓ।", "Kot paa ke jaao.", "everyday"),
    ("ਤੁਹਾਡੀ ਮਾਂ ਕਿੱਥੇ ਹੈ?", "Tuhadi maa kithe hai?", "everyday"),
    ("ਉਹ ਰਸੋਈ ਵਿੱਚ ਹੈ।", "Oh rasoyi vich hai.", "everyday"),
    ("ਅਸੀਂ ਅੱਜ ਪਾਰਕ ਜਾਵਾਂਗੇ।", "Assi ajj paark javaange.", "everyday"),
    ("ਦੁਕਾਨ ਕਦੋਂ ਖੁੱਲ੍ਹਦੀ ਹੈ?", "Dukaan kadon khuldi hai?", "everyday"),
    ("ਸਵੇਰੇ ਦਸ ਵਜੇ।", "Savere das vaje.", "everyday"),
    ("ਮੈਂ ਕੱਲ੍ਹ ਨਹੀਂ ਆ ਸਕਦਾ।", "Main kallh nahi aa sakda.", "everyday"),
    ("ਬੱਸ ਕਦੋਂ ਆਵੇਗੀ?", "Bass kadon aavegi?", "everyday"),
    ("ਦਰਵਾਜ਼ਾ ਬੰਦ ਕਰੋ।", "Darvaaza band karo.", "everyday"),
    ("ਮੇਰੀ ਭੁੱਖ ਲੱਗੀ ਹੈ।", "Meri bhukh laggi hai.", "everyday"),
    ("ਖਿੜਕੀ ਖੋਲ੍ਹੋ।", "Khidki kholo.", "everyday"),
    # news
    ("ਸਰਕਾਰ ਨੇ ਨਵੀਂ ਨੀਤੀ ਦਾ ਐਲਾਨ ਕੀਤਾ।", "Sarkaar ne navi neeti da ailaan kitta.", "news"),
    ("ਪੰਜਾਬ ਵਿੱਚ ਮਾਨਸੂਨ ਸ਼ੁਰੂ ਹੋ ਗਿਆ ਹੈ।", "Punjab vich maansoon shuru ho gaya hai.", "news"),
    ("ਚੋਣਾਂ ਦੀਆਂ ਤਾਰੀਖ਼ਾਂ ਦਾ ਐਲਾਨ ਹੋ ਗਿਆ।", "Chonaan dian taarikhaan da ailaan ho gaya.", "news"),
    ("ਕਿਸਾਨਾਂ ਨੇ ਵਿਰੋਧ ਪ੍ਰਦਰਸ਼ਨ ਕੀਤਾ।", "Kisanaan ne virodh pardarshn kitta.", "news"),
    ("ਅੰਮ੍ਰਿਤਸਰ ਵਿੱਚ ਨਵਾਂ ਹਸਪਤਾਲ ਬਣੇਗਾ।", "Amritsar vich navaan hospital banega.", "news"),
    ("ਪ੍ਰਧਾਨ ਮੰਤਰੀ ਨੇ ਕਿਹਾ ਕਿ ਦੇਸ਼ ਤਰੱਕੀ ਕਰ ਰਿਹਾ ਹੈ।", "Pradhaan Mantri ne kiha ki desh tarakki kar reha hai.", "news"),
    ("ਦੋ ਟਰੱਕਾਂ ਦੀ ਟੱਕਰ ਵਿੱਚ ਤਿੰਨ ਜ਼ਖ਼ਮੀ।", "Do trakkaan di takkar vich tinn zakhmee.", "news"),
    ("ਪੁਲਿਸ ਨੇ ਦੋਸ਼ੀ ਨੂੰ ਗ੍ਰਿਫ਼ਤਾਰ ਕੀਤਾ।", "Police ne doshi nu griftaar kitta.", "news"),
    ("ਸੂਬੇ ਵਿੱਚ ਬਿਜਲੀ ਸੰਕਟ ਗਹਿਰਾ ਹੋਇਆ।", "Soobe vich bijli sankat gehra hoya.", "news"),
    ("ਵਿਦੇਸ਼ੀ ਨਿਵੇਸ਼ਕਾਂ ਨੇ ਦਿਲਚਸਪੀ ਦਿਖਾਈ।", "Videshi niveeshkaan ne dilchaspi dikhaai.", "news"),
    ("ਖੇਡਾਂ ਵਿੱਚ ਪੰਜਾਬ ਨੇ ਸੋਨੇ ਦਾ ਤਮਗਾ ਜਿੱਤਿਆ।", "Khedaan vich Punjab ne sone da tamga jitta.", "news"),
    ("ਮਹਿੰਗਾਈ ਦਰ ਵਿੱਚ ਵਾਧਾ ਹੋਇਆ ਹੈ।", "Mehngaai dar vich vaadha hoya hai.", "news"),
    ("ਨਵੀਂ ਰੇਲਗੱਡੀ ਸੇਵਾ ਸ਼ੁਰੂ ਕੀਤੀ ਗਈ।", "Navi relgaddi seva shuru kiti gayi.", "news"),
    ("ਮੁੱਖ ਮੰਤਰੀ ਨੇ ਅਧਿਕਾਰੀਆਂ ਨਾਲ ਮੀਟਿੰਗ ਕੀਤੀ।", "Mukhh Mantri ne adhikaarian naal meeting kiti.", "news"),
    ("ਦੇਸ਼ ਵਿੱਚ ਡਿਜ਼ੀਟਲ ਭੁਗਤਾਨ ਵੱਧ ਰਿਹਾ ਹੈ।", "Desh vich digital bhugtaan vadh reha hai.", "news"),
    ("ਸਿੱਖਿਆ ਵਿਭਾਗ ਨੇ ਨਵਾਂ ਪਾਠਕ੍ਰਮ ਜਾਰੀ ਕੀਤਾ।", "Sikhia vibhaag ne navaan paathkram jaari kitta.", "news"),
    ("ਪੰਜਾਬੀ ਯੂਨੀਵਰਸਿਟੀ ਵਿੱਚ ਦਾਖ਼ਲੇ ਸ਼ੁਰੂ ਹੋਏ।", "Punjabi University vich daakhle shuru hoye.", "news"),
    ("ਸੜਕਾਂ ਦੀ ਮੁਰੰਮਤ ਦਾ ਕੰਮ ਜਾਰੀ ਹੈ।", "Sadkaan di murammat da kamm jaari hai.", "news"),
    ("ਨਵੀਂ ਬੱਸ ਸੇਵਾ ਪਿੰਡਾਂ ਤੱਕ ਪਹੁੰਚੇਗੀ।", "Navi bass seva pindaan takk pahunchegi.", "news"),
    ("ਬਾਰਡਰ ਤੇ ਸੁਰੱਖਿਆ ਵਧਾਈ ਗਈ।", "Border te surakhia vadhaai gayi.", "news"),
    # gurbani
    ("ਵਾਹਿਗੁਰੂ ਜੀ ਕਾ ਖ਼ਾਲਸਾ, ਵਾਹਿਗੁਰੂ ਜੀ ਕੀ ਫ਼ਤਹਿ।", "Waheguru Ji Ka Khalsa, Waheguru Ji Ki Fateh.", "gurbani"),
    ("ਇੱਕ ਓਅੰਕਾਰ ਸਤਿ ਨਾਮੁ ਕਰਤਾ ਪੁਰਖੁ।", "Ik Oankaar Sat Naam Karta Purkhu.", "gurbani"),
    ("ਸਤਿ ਸ੍ਰੀ ਅਕਾਲ।", "Sat Sri Akaal.", "gurbani"),
    ("ਨਾਮ ਜਪਣਾ, ਕਿਰਤ ਕਰਨੀ, ਵੰਡ ਛਕਣਾ।", "Naam japna, kirat karni, vand chhakna.", "gurbani"),
    ("ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ ਸਾਡੇ ਸ਼ਾਸ਼ਵਤ ਗੁਰੂ ਹਨ।", "Guru Granth Sahib Ji saade shashvat Guru han.", "gurbani"),
    ("ਸਿਮਰਨ ਕਰਨ ਨਾਲ ਮਨ ਨੂੰ ਸ਼ਾਂਤੀ ਮਿਲਦੀ ਹੈ।", "Simran karn naal man nu shanti mildi hai.", "gurbani"),
    ("ਸਭ ਮਿਲਿ ਗਾਵਹੁ ਪ੍ਰਭ ਕੀ ਬਾਣੀ।", "Sabh mil gaavho Prabh ki Baani.", "gurbani"),
    ("ਪ੍ਰਭੂ ਕਿਰਪਾ ਕਰੋ।", "Prabhu kirpa karo.", "gurbani"),
    ("ਅਰਦਾਸ ਕਰਕੇ ਕੰਮ ਸ਼ੁਰੂ ਕਰੋ।", "Ardaas karke kamm shuru karo.", "gurbani"),
    ("ਗੁਰਦੁਆਰੇ ਵਿੱਚ ਕੀਰਤਨ ਹੋ ਰਿਹਾ ਸੀ।", "Gurdware vich keertan ho reha si.", "gurbani"),
    ("ਲੰਗਰ ਸਭ ਲਈ ਬਰਾਬਰ ਹੁੰਦਾ ਹੈ।", "Langar sabh layi baraabar hunda hai.", "gurbani"),
    ("ਪੰਜ ਪਿਆਰਿਆਂ ਨੇ ਖੰਡੇ ਦੀ ਪਾਹੁਲ ਛਕੀ।", "Panj Piaarean ne khande di paahul chhaki.", "gurbani"),
    ("ਸੱਚਖੰਡ ਵਿੱਚ ਵਸਦਾ ਨਿਰੰਕਾਰ।", "Sachkhand vich vasda Nirankar.", "gurbani"),
    ("ਮਨ ਤੂੰ ਜੋਤਿ ਸਰੂਪੁ ਹੈ ਆਪਣਾ ਮੂਲੁ ਪਛਾਣੁ।", "Man toon jot saroop hai aapna mool pachhaan.", "gurbani"),
    ("ਸੇਵਾ ਕਰਨੀ ਸਭ ਤੋਂ ਵੱਡੀ ਪੂਜਾ ਹੈ।", "Seva karni sabh ton vaddi pooja hai.", "gurbani"),
    ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਨੇ ਇੱਕਤਾ ਦਾ ਸੰਦੇਸ਼ ਦਿੱਤਾ।", "Guru Nanak Dev Ji ne ikkta da sandesh ditta.", "gurbani"),
    ("ਚੜ੍ਹਦੀ ਕਲਾ ਵਿੱਚ ਰਹੋ।", "Charhdi Kala vich raho.", "gurbani"),
    # mixed
    ("ਉਸਨੇ ਬਹੁਤ ਮਿਹਨਤ ਨਾਲ ਪ੍ਰੀਖਿਆ ਪਾਸ ਕੀਤੀ।", "Usne bahut mehnat naal parikha paas kiti.", "mixed"),
    ("ਖੇਤਾਂ ਵਿੱਚ ਕਣਕ ਦੀ ਫ਼ਸਲ ਲਹਿਲਹਾਉਂਦੀ ਹੈ।", "Khetaan vich kanak di fasal lehlahaundi hai.", "mixed"),
    ("ਸ਼ਹਿਰ ਵਿੱਚ ਟ੍ਰੈਫ਼ਿਕ ਬਹੁਤ ਜ਼ਿਆਦਾ ਹੈ।", "Shehar vich traffic bahut ziaada hai.", "mixed"),
    ("ਉਸਦੀ ਆਵਾਜ਼ ਬਹੁਤ ਮਿੱਠੀ ਸੀ।", "Usdi awaaz bahut mithi si.", "mixed"),
    ("ਬੱਚਿਆਂ ਨੇ ਖੇਡ ਵਿੱਚ ਜਿੱਤ ਹਾਸਲ ਕੀਤੀ।", "Bachhiaan ne khed vich jitt haasil kiti.", "mixed"),
    ("ਪਿੰਡ ਵਿੱਚ ਮੇਲਾ ਲੱਗਿਆ ਹੈ।", "Pind vich mela lagga hai.", "mixed"),
    ("ਦਰਿਆ ਦਾ ਪਾਣੀ ਬਹੁਤ ਠੰਡਾ ਸੀ।", "Daria da paani bahut thanda si.", "mixed"),
    ("ਉਸਨੇ ਆਪਣਾ ਵਾਅਦਾ ਪੂਰਾ ਕੀਤਾ।", "Usne apna vaada poora kitta.", "mixed"),
    ("ਰਾਤ ਨੂੰ ਤਾਰੇ ਬਹੁਤ ਸੁੰਦਰ ਲੱਗਦੇ ਹਨ।", "Raat nu taare bahut sundar lagde han.", "mixed"),
    ("ਉਹ ਹਮੇਸ਼ਾ ਸੱਚ ਬੋਲਦਾ ਹੈ।", "Oh hamesha sach bolda hai.", "mixed"),
    ("ਮਾਂ ਦਾ ਪਿਆਰ ਸਭ ਤੋਂ ਉੱਚਾ ਹੈ।", "Maa da pyaar sabh ton uccha hai.", "mixed"),
    ("ਕਲਾਕਾਰ ਨੇ ਸੁੰਦਰ ਚਿੱਤਰ ਬਣਾਇਆ।", "Kalaakar ne sundar chittar banaaya.", "mixed"),
    ("ਪਰਿਵਾਰ ਨਾਲ ਸਮਾਂ ਬਿਤਾਓ।", "Parivaar naal samaan bitaao.", "mixed"),
]

# ─────────────────────────────────────────────────────────────────────────────
# 2. FULL SLOT TABLES (expanded for maximum coverage)
# ─────────────────────────────────────────────────────────────────────────────

SUBJECTS = [
    ("ਰਾਜ", "Raaj"), ("ਸੀਮਾ", "Seema"), ("ਅਮਰ", "Amar"),
    ("ਗੁਰਪ੍ਰੀਤ", "Gurpreet"), ("ਮੋਹਨ", "Mohan"), ("ਕਮਲ", "Kamal"),
    ("ਹਰਪ੍ਰੀਤ", "Harpreet"), ("ਸਿਮਰਨ", "Simran"), ("ਦਵਿੰਦਰ", "Davinder"),
    ("ਕਿਰਨ", "Kiran"), ("ਬਲਜੀਤ", "Baljeet"), ("ਨਵਦੀਪ", "Navdeep"),
    ("ਰਣਜੀਤ", "Ranjeet"), ("ਪ੍ਰੀਤਮ", "Preetam"), ("ਜਸਵੰਤ", "Jaswant"),
    ("ਮਨਪ੍ਰੀਤ", "Manpreet"), ("ਤਰਨਜੀਤ", "Taranjeet"), ("ਲਖਵਿੰਦਰ", "Lakhvinder"),
    ("ਦਲਜੀਤ", "Daljeet"), ("ਸੁਖਵਿੰਦਰ", "Sukhvinder"),
]

PLACES = [
    ("ਦਿੱਲੀ", "Dilli"), ("ਅੰਮ੍ਰਿਤਸਰ", "Amritsar"),
    ("ਲੁਧਿਆਣਾ", "Ludhiana"), ("ਚੰਡੀਗੜ੍ਹ", "Chandigarh"),
    ("ਪਟਿਆਲਾ", "Patiala"), ("ਜਲੰਧਰ", "Jalandhar"),
    ("ਬਠਿੰਡਾ", "Bathinda"), ("ਮੋਹਾਲੀ", "Mohali"),
    ("ਫ਼ਿਰੋਜ਼ਪੁਰ", "Firozpur"), ("ਫ਼ਰੀਦਕੋਟ", "Faridkot"),
    ("ਗੁਰਦਾਸਪੁਰ", "Gurdaspur"), ("ਰੋਪੜ", "Ropar"),
    ("ਗੁਰਦੁਆਰੇ", "gurdware"), ("ਬਾਜ਼ਾਰ", "baazaar"),
    ("ਸਕੂਲ", "school"), ("ਹਸਪਤਾਲ", "hospital"),
    ("ਦਫ਼ਤਰ", "daftar"), ("ਖੇਤ", "khet"),
    ("ਪਾਰਕ", "paark"), ("ਮੰਦਰ", "mandar"),
]

FOODS = [
    ("ਦਾਲ", "daal"), ("ਰੋਟੀ", "roti"), ("ਚਾਵਲ", "chaaval"),
    ("ਸਾਗ", "saag"), ("ਪਰਾਂਠਾ", "parantha"), ("ਖੀਰ", "kheer"),
    ("ਲੱਸੀ", "lassi"), ("ਮੱਖਣ", "makhan"), ("ਪਨੀਰ", "paneer"),
    ("ਸਰ੍ਹੋਂ", "sarhon"), ("ਕੜੀ", "kadhi"), ("ਛੋਲੇ", "chhole"),
    ("ਅਚਾਰ", "achaar"), ("ਮੱਕੀ", "makki"), ("ਚਾਹ", "chah"),
]

TOPICS = [
    ("ਸਿੱਖਿਆ", "sikhia"), ("ਸਿਹਤ", "sihat"), ("ਖੇਤੀਬਾੜੀ", "khetibari"),
    ("ਪਾਣੀ", "paani"), ("ਬਿਜਲੀ", "bijli"), ("ਟੈਕਸ", "tax"),
    ("ਸੜਕਾਂ", "sadkaan"), ("ਰੋਜ਼ਗਾਰ", "rozgaar"), ("ਵਾਤਾਵਰਣ", "vaataavaran"),
    ("ਸੁਰੱਖਿਆ", "surakhia"),
]

EVENTS = [
    ("ਹੜ੍ਹ", "hadh"), ("ਅੱਗਜ਼ਨੀ", "aggzani"), ("ਹਾਦਸਾ", "haadsa"),
    ("ਮੇਲਾ", "mela"), ("ਧਰਨਾ", "dharna"), ("ਸਮਾਗਮ", "samagam"),
    ("ਚੋਣਾਂ", "chonaan"), ("ਹੜਤਾਲ", "hadtaal"), ("ਜਲਸਾ", "jalsa"),
    ("ਟੂਰਨਾਮੈਂਟ", "tournament"),
]

VERBS_GOING = [
    ("ਜਾ ਰਿਹਾ ਹੈ", "ja reha hai"),
    ("ਜਾਵੇਗਾ", "jaavega"),
    ("ਗਿਆ ਸੀ", "gaya si"),
    ("ਜਾਣਾ ਚਾਹੁੰਦਾ ਹੈ", "jaana chahunda hai"),
]

VERBS_EATING = [
    ("ਖਾਧਾ", "khaadha"),
    ("ਖਾ ਰਿਹਾ ਹੈ", "kha reha hai"),
    ("ਖਾਵੇਗਾ", "khaavega"),
    ("ਖਾਣਾ ਪਸੰਦ ਕਰਦਾ ਹੈ", "khaana pasand karda hai"),
]

DISCOURSE = [
    ("ਪਰ", "par"), ("ਅਤੇ", "ate"), ("ਇਸ ਲਈ", "is lai"),
    ("ਫਿਰ ਵੀ", "fir vi"), ("ਕਿਉਂਕਿ", "kyunki"),
    ("ਜਦੋਂ ਕਿ", "jadon ki"), ("ਇਸ ਤੋਂ ਇਲਾਵਾ", "is ton ilaava"),
]

# ─────────────────────────────────────────────────────────────────────────────
# 3. TEMPLATE DEFINITIONS
# ─────────────────────────────────────────────────────────────────────────────

def expand_all() -> List[Tuple[str, str, str]]:
    results = []
    seen = set()

    def add(g, r, d):
        if g not in seen:
            seen.add(g)
            results.append((g, r, d))

    # --- Template group A: Subject going to place ---
    for (s_g, s_r), (p_g, p_r), (v_g, v_r) in product(SUBJECTS, PLACES, VERBS_GOING):
        g = f"{s_g} {p_g} {v_g}।"
        r = f"{s_r} {p_r} {v_r}."
        add(g, r, "everyday")

    # --- Template group B: Subject eating food ---
    for (s_g, s_r), (f_g, f_r), (v_g, v_r) in product(SUBJECTS, FOODS, VERBS_EATING):
        g = f"{s_g} ਨੇ {f_g} {v_g}।"
        r = f"{s_r} ne {f_r} {v_r}."
        add(g, r, "everyday")

    # --- Template group C: Question - place location ---
    for (p_g, p_r) in PLACES:
        add(f"{p_g} ਕਿੱਥੇ ਹੈ?", f"{p_r} kithe hai?", "everyday")
        add(f"ਕੀ ਤੁਸੀਂ {p_g} ਜਾਣਾ ਚਾਹੁੰਦੇ ਹੋ?",
            f"Ki tusi {p_r} jaana chahunde ho?", "everyday")

    # --- Template group D: Subject at place (sampled, not full cartesian) ---
    d_pairs = list(product(SUBJECTS, PLACES))
    random.shuffle(d_pairs)
    for (s_g, s_r), (p_g, p_r) in d_pairs[:80]:   # cap at 80
        add(f"ਕੀ {s_g} {p_g} ਵਿੱਚ ਹੈ?",
            f"Ki {s_r} {p_r} vich hai?", "everyday")

    # --- Template group D2: Gurbani sentence patterns ---
    gurbani_subjects = [
        ("ਵਾਹਿਗੁਰੂ", "Waheguru"), ("ਪ੍ਰਭੂ", "Prabhu"),
        ("ਗੁਰੂ ਜੀ", "Guru Ji"), ("ਅਕਾਲ ਪੁਰਖ", "Akaal Purkh"),
    ]
    gurbani_actions = [
        ("ਦੀ ਕਿਰਪਾ ਸਦਾ ਰਹੇ।", "di kirpa sadaa rahe."),
        ("ਦਾ ਨਾਮ ਜਪੋ।", "da naam japo."),
        ("ਦੀ ਸ਼ਰਨ ਵਿੱਚ ਆਓ।", "di sharan vich aao."),
        ("ਦੀ ਭਗਤੀ ਕਰੋ।", "di bhagti karo."),
        ("ਦਾ ਸ਼ੁਕਰ ਕਰੋ।", "da shukar karo."),
    ]
    for (s_g, s_r), (a_g, a_r) in product(gurbani_subjects, gurbani_actions):
        add(f"{s_g} {a_g}", f"{s_r} {a_r}", "gurbani")

    gurbani_places = [
        ("ਗੁਰਦੁਆਰੇ", "gurdware"), ("ਦਰਬਾਰ ਸਾਹਿਬ", "Darbaar Sahib"),
        ("ਅਨੰਦਪੁਰ ਸਾਹਿਬ", "Anandpur Sahib"), ("ਹਰਿਮੰਦਰ ਸਾਹਿਬ", "Harmandar Sahib"),
    ]
    gurbani_activities = [
        ("ਵਿੱਚ ਕੀਰਤਨ ਹੋ ਰਿਹਾ ਹੈ।", "vich keertan ho reha hai."),
        ("ਵਿੱਚ ਅਰਦਾਸ ਹੋਈ।", "vich ardaas hoyi."),
        ("ਵਿੱਚ ਸੰਗਤ ਇਕੱਠੀ ਹੋਈ।", "vich sangat ikatthi hoyi."),
        ("ਵਿੱਚ ਲੰਗਰ ਵਰਤਾਇਆ ਗਿਆ।", "vich langar vartaaya gaya."),
        ("ਵਿੱਚ ਪਾਠ ਹੋਇਆ।", "vich paath hoya."),
        ("ਵਿੱਚ ਦੀਵਾਨ ਸਜਿਆ।", "vich divaan sajya."),
    ]
    for (p_g, p_r), (a_g, a_r) in product(gurbani_places, gurbani_activities):
        add(f"{p_g} {a_g}", f"{p_r} {a_r}", "gurbani")

    # --- Template group E: News - government + topic ---
    news_templates_e = [
        ("ਸਰਕਾਰ ਨੇ {t_g} ਬਾਰੇ ਫ਼ੈਸਲਾ ਕੀਤਾ।",
         "Sarkaar ne {t_r} baare faisla kitta."),
        ("ਸਰਕਾਰ ਨੇ {t_g} ਨੀਤੀ ਵਿੱਚ ਬਦਲਾਅ ਕੀਤਾ।",
         "Sarkaar ne {t_r} neeti vich badlaav kitta."),
        ("{t_g} ਵਿੱਚ ਸੁਧਾਰ ਲਈ ਨਵੀਂ ਯੋਜਨਾ ਬਣਾਈ ਗਈ।",
         "{t_r} vich sudhaar layi navi yojnaa banaai gayi."),
    ]
    for (t_g, t_r), (tmpl_g, tmpl_r) in product(TOPICS, news_templates_e):
        g = tmpl_g.replace("{t_g}", t_g)
        r = tmpl_r.replace("{t_r}", t_r)
        add(g, r, "news")

    # --- Template group F: News - place + event ---
    news_templates_f = [
        ("{p_g} ਵਿੱਚ {e_g} ਹੋਇਆ।", "{p_r} vich {e_r} hoya."),
        ("{p_g} ਵਿੱਚ {e_g} ਦੀ ਖ਼ਬਰ ਆਈ।", "{p_r} vich {e_r} di khabar aai."),
        ("ਪੁਲਿਸ ਨੇ {p_g} ਵਿੱਚ {e_g} ਤੋਂ ਬਾਅਦ ਕਾਰਵਾਈ ਕੀਤੀ।",
         "Police ne {p_r} vich {e_r} ton baad kaarvaai kiti."),
    ]
    for (p_g, p_r), (e_g, e_r), (tmpl_g, tmpl_r) in product(PLACES, EVENTS, news_templates_f):
        g = tmpl_g.replace("{p_g}", p_g).replace("{e_g}", e_g)
        r = tmpl_r.replace("{p_r}", p_r).replace("{e_r}", e_r)
        add(g, r, "news")

    # --- Template group G: Compound sentences (discourse markers) ---
    # Only join seed pairs — keeps quality high
    for (g1, r1, _), (g2, r2, _) in product(SEEDS[:20], SEEDS[20:40]):
        for (d_g, d_r) in DISCOURSE:
            c_g1 = re.sub(r'[।?\.]+$', '', g1)
            c_r1 = re.sub(r'[\.?]+$', '', r1)
            c_g2 = re.sub(r'[।?\.]+$', '', g2)
            c_r2 = re.sub(r'[\.?]+$', '', r2)
            g = f"{c_g1} {d_g}, {c_g2}।"
            r = f"{c_r1} {d_r}, {c_r2}."
            add(g, r, "mixed")

    return results


# ─────────────────────────────────────────────────────────────────────────────
# 4. BUILD, SPLIT, WRITE
# ─────────────────────────────────────────────────────────────────────────────

def stratified_split(pairs, train=0.8, val=0.1):
    """Domain-stratified 80/10/10 split."""
    by_domain = {}
    for p in pairs:
        by_domain.setdefault(p[2], []).append(p)

    train_set, val_set, test_set = [], [], []
    for domain, items in by_domain.items():
        random.shuffle(items)
        n = len(items)
        t = int(n * train)
        v = int(n * val)
        train_set.extend(items[:t])
        val_set.extend(items[t:t+v])
        test_set.extend(items[t+v:])

    random.shuffle(train_set)
    random.shuffle(val_set)
    random.shuffle(test_set)
    return train_set, val_set, test_set


def write_jsonl(pairs, path):
    with open(path, "w", encoding="utf-8") as f:
        for i, (g, r, d) in enumerate(pairs, 1):
            f.write(json.dumps({"id": i, "gurmukhi": g, "roman": r, "domain": d},
                               ensure_ascii=False) + "\n")


def write_tsv(pairs, path):
    with open(path, "w", encoding="utf-8") as f:
        f.write("id\tgurmukhi\troman\tdomain\n")
        for i, (g, r, d) in enumerate(pairs, 1):
            f.write(f"{i}\t{g}\t{r}\t{d}\n")


def write_txt(pairs, path):
    with open(path, "w", encoding="utf-8") as f:
        for g, r, _ in pairs:
            f.write(f"{g}\n{r}\n\n")


def main():
    print("=" * 60)
    print("MASTER GURMUKHI→ROMAN DATASET GENERATOR")
    print("=" * 60)

    # Step 1: Seeds
    all_pairs = list(SEEDS)
    seed_gurmukhi = {p[0] for p in all_pairs}

    # Step 2: Template expansion (deduplicated against seeds)
    expanded = expand_all()
    new = [p for p in expanded if p[0] not in seed_gurmukhi]
    all_pairs.extend(new)
    print(f"\nSeeds:              {len(SEEDS):>6}")
    print(f"Template expanded:  {len(new):>6}")
    print(f"Total unique pairs: {len(all_pairs):>6}")

    # Step 3: Domain distribution
    dist = Counter(p[2] for p in all_pairs)
    print(f"\nDomain distribution:")
    for d, c in sorted(dist.items()):
        print(f"  {d:12s}: {c:5d}  ({c/len(all_pairs)*100:.1f}%)")

    # Step 4: Stratified split
    train, val, test = stratified_split(all_pairs)
    print(f"\nSplit:")
    print(f"  train: {len(train)}  val: {len(val)}  test: {len(test)}")

    # Step 5: Write all formats
    write_jsonl(all_pairs, f"{OUT_DIR}/master_dataset.jsonl")
    write_tsv(all_pairs,   f"{OUT_DIR}/master_dataset.tsv")
    write_txt(all_pairs,   f"{OUT_DIR}/master_dataset.txt")
    write_jsonl(train,     f"{OUT_DIR}/train.jsonl")
    write_jsonl(val,       f"{OUT_DIR}/val.jsonl")
    write_jsonl(test,      f"{OUT_DIR}/test.jsonl")

    # Step 6: Stats file
    stats = {
        "total": len(all_pairs),
        "seeds": len(SEEDS),
        "template_expanded": len(new),
        "domain_distribution": dict(dist),
        "split": {"train": len(train), "val": len(val), "test": len(test)},
        "formats": ["jsonl", "tsv", "txt"],
        "transliteration_scheme": "practical/phonetic (informal)",
    }
    with open(f"{OUT_DIR}/stats.json", "w") as f:
        json.dump(stats, f, indent=2)

    print(f"\nAll files written to ./{OUT_DIR}/")
    print("  master_dataset.jsonl")
    print("  master_dataset.tsv")
    print("  master_dataset.txt")
    print("  train.jsonl / val.jsonl / test.jsonl")
    print("  stats.json")
    print("\nDONE.")


if __name__ == "__main__":
    main()