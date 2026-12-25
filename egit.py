from tokenizers import Tokenizer, models, trainers, pre_tokenizers

# 1) Sözlüğü metin.txt'den eğit
benim = Tokenizer(models.BPE(unk_token="[UNK]"))
benim.pre_tokenizer = pre_tokenizers.Whitespace()  # önce boşluk ve noktalamadan böl
egitmen = trainers.BpeTrainer(vocab_size=1024, special_tokens=["[UNK]"])
benim.train(["metin.txt"], egitmen)
benim.save("tokenizer.json")
print("Sözlük büyüklüğü:", benim.get_vocab_size())

# 2) Hazır bir tokenizer indir (GPT-2, ağırlıkla İngilizce ile eğitildi)
hazir = Tokenizer.from_pretrained("openai-community/gpt2")

# 3) Aynı cümleleri ikisiyle böl ve say
cumleler = [
    "Bugün okula giderken arkadaşlarımla karşılaştım.",
    "I met my friends while going to school today.",
]
for cumle in cumleler:
    print("\nCümle:", cumle)
    parcalar = benim.encode(cumle).tokens
    print("Benim:", len(parcalar), "token", parcalar)
    print("GPT-2:", len(hazir.encode(cumle).ids), "token")
