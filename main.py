import json
import random

# --- CONFIGURATION & LEXICONS ---
## I need to expand these in order to make the dataset more complex and noisy, while still maintaining a clear 
## mapping to the clean target.
## Actually, need to do that with all the componets of the input, not just the jargon. The hooks, the emojis, 
## the hashtags, all of that should be more varied and less predictable...

jargon_data = [
    {"jargon": "disrupter le marché", "normal": "innover sur le marché"},
    {"jargon": "onboarder les talents", "normal": "recruter de nouveaux employés"},
    {"jargon": "itérer sur la roadmap", "normal": "modifier le planning de projet"},
    {"jargon": "faire un deep dive", "normal": "analyser en profondeur"},
    {"jargon": "scaler la structure", "normal": "développer l'entreprise"},
    {"jargon": "challenger le statu quo", "normal": "remettre en question les habitudes"}
]

emoji_pool = ["🚀", "🔥", "💎", "🎯", "📊", "🧠", "✨", "🙌", "📈", "💡", "🤖", "🤝", "🌍"]
hashtags = ["#Growth", "#Mindset", "#Success", "#Innovation", "#Agile", "#Leadership", "#IA", "#FutureOfWork"]

templates = [
    "{hook}\n\nIl est temps de {jargon} {emojis}\n\nC'est la clé pour {jargon}. {emojis}\n\n{tags}",
    "Fier de {jargon} avec mes équipes ! {emojis}\n\nOn continue de {jargon} pour le futur. {emojis}\n\n{tags}"
]

hooks = ["ALERTE 🚨", "Le saviez-vous ?", "Arrêtez tout ! 🛑", "Opinion impopulaire :"]

# --- GENERATION LOGIC ---

def get_emoji_chain(max_limit=5, decay_rate=0.5):
    """Generates a string of emojis with decreasing probability."""
    chain = []
    for i in range(max_limit):
        # Probability of adding another emoji decreases with each step
        if random.random() < (decay_rate ** i):
            chain.append(random.choice(emoji_pool))
        else:
            break
    return "".join(chain)

def get_random_tags(count=3):
    """Returns a string of 1 to 'count' random hashtags."""
    selected = random.sample(hashtags, k=random.randint(1, count))
    return " ".join(selected)

def generate_complex_dataset(num_samples=1000):
    dataset = []
    for _ in range(num_samples):
        term = random.choice(jargon_data)
        template = random.choice(templates)
        
        # Build the noisy input
        input_text = template.format(
            hook=random.choice(hooks),
            jargon=term["jargon"],
            emojis=get_emoji_chain(),
            tags=get_random_tags()
        )
        
        # The target remains clean, professional French
        # We ensure the target reflects the logic of the chosen term
        target_text = f"Il est nécessaire de {term['normal']} pour progresser."
        
        dataset.append({"input": input_text, "target": target_text})
    
    return dataset

# --- EXECUTION ---
final_dataset = generate_complex_dataset(1000)

with open("linkedin_synthetic_v2.jsonl", "w", encoding="utf-8") as f:
    for entry in final_dataset:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")

print(f"Generated {len(final_dataset)} pairs with probabilistic emoji chaining.")