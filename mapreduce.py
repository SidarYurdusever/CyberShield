from collections import defaultdict

def map_function(records):
    """Mahalle bazlı (neighbourhood) ilan sayısını map eder."""
    return [(r.get("mahalle", "Bilinmiyor"), 1) for r in records]

def reduce_function(mapped_data):
    """Mahallelerdeki toplam ilan sayılarını hesaplar."""
    result = defaultdict(int)
    for key, value in mapped_data:
        result[key] += value
    return dict(result)

def detect_attacks(records, threshold=5):
    """
    Saldırı tespiti yerine; aynı host_id_hash ile çok fazla 
    ilanı olan 'şüpheli' veya 'dominat' ev sahiplerini bulur.
    """
    host_count = defaultdict(int)
    for r in records:
        h_hash = r.get("host_hash")
        if h_hash:
            host_count[h_hash] += 1

    suspicious_hosts = [h for h, count in host_count.items() if count >= threshold]
    return suspicious_hosts