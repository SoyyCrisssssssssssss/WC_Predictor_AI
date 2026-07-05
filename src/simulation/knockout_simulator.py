from src.ml.match_engine import MatchEngine
from src.ml.predictor import MatchPredictor
from src.data.knockout_bracket import (
    ROUND_OF_16,
    QUARTERFINALS,
    SEMIFINALS,
    FINAL
)


class KnockoutSimulator:

    def __init__(self):

        self.engine = MatchEngine()

    def play_round(self, matches):

        winners = []
        results = []

        for home, away in matches:

            prediction, probs = self.predictor.predict(
                home,
                away,
                neutral=True
            )

            home_score, away_score = self.goal_generator.generate(
                prediction,
                probs
            )

            if prediction == "HOME_WIN":

                while match["home_score"] <= match["away_score"]:

                    match = self.simulator.simulate(

                        home,

                        away,

                        neutral=True

                    )

                winner = match["winner"]
                results.append({

                    "home": home,

                    "away": away,

                    "home_score": match["home_score"],

                    "away_score": match["away_score"],

                    "winner": winner

                })

                winners.append(winner)
            elif prediction == "AWAY_WIN":
                
                while match["away_score"] <= match["home_score"]:

                    match = self.simulator.simulate(

                        home,

                        away
                    )
                winner = away
            else:

                while match["away_score"] <= match["home_score"]:

                    match = self.simulator.simulate(

                        home,

                        away

                    )
                if match["home_score"] > match["away_score"]:

                    winner = home

                else:

                    winner = away
            winners.append(winner)

            results.append({

                "home": home,
                "away": away,
                "home_score": home_score,
                "away_score": away_score,
                "winner": winner

            })

        return winners, results
    def create_round(self, winners, bracket):

        matches = []

        for home_index, away_index in bracket:

            matches.append(

                (

                    winners[home_index],

                    winners[away_index]

                )

            )

        return matches


    def play_knockout(self, round32):

        winners32, results32 = self.play_round(round32)

        round16 = self.create_round(

            winners32,

            ROUND_OF_16

        )

        winners16, results16 = self.play_round(round16)

        quarterfinals = self.create_round(

            winners16,

            QUARTERFINALS

        )

        winners8, results8 = self.play_round(quarterfinals)

        semifinals = self.create_round(

            winners8,

            SEMIFINALS

        )

        winners4, results4 = self.play_round(semifinals)

        final = self.create_round(

            winners4,

            FINAL

        )

        champion, final_result = self.play_round(final)

        return {

            "round32": results32,

            "round16": results16,

            "quarterfinals": results8,

            "semifinals": results4,

            "final": final_result,

            "champion": champion[0]

        }