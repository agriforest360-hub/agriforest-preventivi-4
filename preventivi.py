print("=== Preventivi Agriforest Service ===")

def calcola_preventivo(lavoro, quantita, prezzo_unitario):
    totale = quantita * prezzo_unitario
    iva = totale * 0.22
    totale_con_iva = totale + iva
    
    print("\n--- RISULTATO ---")
    print(f"Lavoro: {lavoro}")
    print(f"Quantità: {quantita}")
    print(f"Prezzo unitario: €{prezzo_unitario}")
    print(f"Totale senza IVA: €{totale:.2f}")
    print(f"IVA (22%): €{iva:.2f}")
    print(f"Totale con IVA: €{totale_con_iva:.2f}")

# Esempio di test
calcola_preventivo("Muretto in cemento armato", 45, 120)
