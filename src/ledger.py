"""Revenue split. Producer + Rawi 85%, platform 10%, youth fund 5%."""
SPLIT = {"maker_and_rawi": 0.85, "platform": 0.10, "youth_fund": 0.05}


def split(amount_aed, rawi_share_of_maker=0.2):
    maker_pool = amount_aed * SPLIT["maker_and_rawi"]
    return {
        "producer": round(maker_pool * (1 - rawi_share_of_maker), 2),
        "rawi": round(maker_pool * rawi_share_of_maker, 2),
        "platform": round(amount_aed * SPLIT["platform"], 2),
        "youth_fund": round(amount_aed * SPLIT["youth_fund"], 2),
    }
