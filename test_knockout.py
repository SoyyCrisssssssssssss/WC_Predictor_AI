from src.simulation.knockout_builder import KnockoutBuilder

builder = KnockoutBuilder()

slots = {

"A1":"Mexico",
"A2":"South Korea",

"B1":"Canada",
"B2":"Switzerland",

"C1":"Brazil",
"C2":"Morocco",

"D1":"USA",
"D2":"Turkey",

"E1":"Germany",
"E2":"Curacao",

"F1":"Japan",
"F2":"Netherlands",

"G1":"Belgium",
"G2":"Iran",

"H1":"Spain",
"H2":"Uruguay",

"I1":"France",
"I2":"Senegal",

"J1":"Argentina",
"J2":"Austria",

"K1":"Portugal",
"K2":"DR Congo",

"L1":"England",
"L2":"Croatia"

}

third = {}

matches = builder.build(slots, third)

for m in matches:

    print(m)