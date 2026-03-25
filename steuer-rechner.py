#!/usr/bin/env python3
"""
Steuer-Rechner: Berechne deinen Steuerverlust bei deutschen Online-Casinos.
Mehr Infos: https://ohne-steuer.casino
"""

STEUER_RATE = 0.053  # 5,3% deutsche Wettsteuer

def berechne_steuerverlust(einsatz_pro_runde: float, anzahl_runden: int) -> dict:
    """
    Berechnet den Steuerverlust bei einem deutschen Casino mit 5,3% Wettsteuer.

    Args:
        einsatz_pro_runde: Einsatz in Euro pro Spielrunde
        anzahl_runden: Anzahl der Spielrunden

    Returns:
        Dictionary mit Gesamteinsatz, Steuerverlust und Ersparnis
    """
    gesamteinsatz = einsatz_pro_runde * anzahl_runden
    steuerverlust = gesamteinsatz * STEUER_RATE
    return {
        "einsatz_pro_runde": einsatz_pro_runde,
        "anzahl_runden": anzahl_runden,
        "gesamteinsatz": round(gesamteinsatz, 2),
        "steuerverlust_deutsch": round(steuerverlust, 2),
        "steuerverlust_steuerfrei": 0.0,
        "ersparnis": round(steuerverlust, 2),
    }


def main():
    print("=" * 50)
    print("💸 STEUER-RECHNER — ohne-steuer.casino")
    print("=" * 50)
    print()

    szenarien = [
        (1, 100),
        (5, 200),
        (10, 100),
        (10, 500),
        (10, 1000),
        (25, 500),
        (50, 200),
        (100, 100),
    ]

    print(f"{'Einsatz':>10} {'Runden':>8} {'Gesamt':>12} {'Steuer (5,3%)':>15} {'Ersparnis':>12}")
    print("-" * 60)

    for einsatz, runden in szenarien:
        r = berechne_steuerverlust(einsatz, runden)
        print(
            f"{einsatz:>9}€ {runden:>8} {r['gesamteinsatz']:>11,.2f}€ "
            f"{r['steuerverlust_deutsch']:>14,.2f}€ {r['ersparnis']:>11,.2f}€"
        )

    print()
    print("Bei steuerfreien Casinos: 0€ Steuerverlust.")
    print("Mehr Infos: https://ohne-steuer.casino")
    print()

    # Interaktiver Modus
    try:
        print("--- Eigene Berechnung ---")
        einsatz = float(input("Dein Einsatz pro Runde (€): "))
        runden = int(input("Anzahl der Runden: "))
        r = berechne_steuerverlust(einsatz, runden)
        print()
        print(f"Gesamteinsatz:     {r['gesamteinsatz']:,.2f}€")
        print(f"Deutsche Steuer:   −{r['steuerverlust_deutsch']:,.2f}€")
        print(f"Steuerfrei:        0,00€")
        print(f"Deine Ersparnis:   +{r['ersparnis']:,.2f}€")
        print()
        print("👉 Spiel schlau: https://ohne-steuer.casino")
    except (ValueError, EOFError):
        pass


if __name__ == "__main__":
    main()
