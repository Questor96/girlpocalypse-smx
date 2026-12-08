import pandas as pd
from pathlib import Path

def score_calc(index, max_index):
    x = index / max_index
    y = -0.675 * pow(x,3) + 1.8000000001575* pow(x,2) + -2.0250000001575*x + 1
    y *= 10  # adjust to [10,1] from [1, 0.1]
    return y

def process_scores(tsv):
    scores = pd.read_csv(tsv, sep="\t")

    total_scores = {}
    df = scores[scores['Eligible for Ranking']]  # implied boolean filter
    df = df.reset_index(drop=True)
    for i in range(2, 11):
        song_df = df.iloc[:, [0, i]].sort_values(by=df.columns[i], ascending=False).reset_index(drop=True)
        for i in range(len(song_df)):
            entrant = song_df.loc[i, song_df.columns[0]]
            score = song_df.loc[i, song_df.columns[1]]
            if score == 0:
                score_val = 0
            else:
                score_val = score_calc(i, len(song_df) - 1)
            try:
                total_scores[entrant] += score_val
            except KeyError:
                total_scores[entrant] = score_val
    return dict(sorted(total_scores.items(), key=lambda item: item[1], reverse=True))

def write_dict(file, my_dict):
    for i, j in my_dict.items():
        file.write(f"{i}\t{round(j, 2):.2f}\n")

def filename_pattern(unique_str_portion) -> str:
    return f"Girlpocalypse World 2026 Results - {unique_str_portion}.tsv"

if __name__ == "__main__":
    local_path = Path(__file__).parent
    tournaments = [
        "Ladybug (Hard)",
        "Bumble Bee (Hard)",
        "Pink Dinosaur (Wild)",
        "Funky Dolphin (Wild)",
        "Pink Fuzzy Bunnies (Wild)",
    ]
    with open(local_path / 'final_results.tsv', "w") as file:
        for tourney_name in tournaments:
            file.write(tourney_name + "\n")
            write_dict(file, process_scores(local_path / filename_pattern(tourney_name)))
            file.write("\n\n")
