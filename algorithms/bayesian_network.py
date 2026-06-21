from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD

def run():

    model = DiscreteBayesianNetwork([
        ("Rain", "Traffic")
    ])

    cpd_rain = TabularCPD(
        variable="Rain",
        variable_card=2,
        values=[[0.7], [0.3]]
    )

    cpd_traffic = TabularCPD(
        variable="Traffic",
        variable_card=2,
        values=[
            [0.9, 0.2],
            [0.1, 0.8]
        ],
        evidence=["Rain"],
        evidence_card=[2]
    )

    model.add_cpds(
        cpd_rain,
        cpd_traffic
    )

    return (
        "Bayesian Network Created\n\n"
        "Rain -> Traffic"
    )