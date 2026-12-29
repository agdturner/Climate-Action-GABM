"""Policy identity and labels for CAG climate-policy opinions."""

from enum import Enum

from gabm.abm.attributes.opinion import OpinionTopicID


class ClimatePolicyID(OpinionTopicID, Enum):
    """Identifier for the six climate policies tracked in the simulation."""

    RENEWABLE_ENERGY = 1
    BAN_FOSSIL_FUEL = 2
    BAN_PETROL_CARS = 3
    GREEN_HOUSING = 4
    CARBON_TAX = 5
    CLIMATE_COMPENSATION = 6

    def __init__(self, policy_id: int):
        super().__init__(policy_id)


ALL_CLIMATE_POLICIES = [
    ClimatePolicyID.RENEWABLE_ENERGY,
    ClimatePolicyID.BAN_FOSSIL_FUEL,
    ClimatePolicyID.BAN_PETROL_CARS,
    ClimatePolicyID.GREEN_HOUSING,
    ClimatePolicyID.CARBON_TAX,
    ClimatePolicyID.CLIMATE_COMPENSATION,
]

PACKAGE_SCOPE = "climate_policy_package"

SURVEY_SHORT_LABELS: dict[ClimatePolicyID, str] = {
    ClimatePolicyID.RENEWABLE_ENERGY: "Accelerate renewable energy roll-out",
    ClimatePolicyID.BAN_FOSSIL_FUEL: "Ban new oil/gas/coal licences",
    ClimatePolicyID.BAN_PETROL_CARS: "Ban new petrol cars by 2030",
    ClimatePolicyID.GREEN_HOUSING: "Green standards for new housing",
    ClimatePolicyID.CARBON_TAX: "Carbon fee and dividend",
    ClimatePolicyID.CLIMATE_COMPENSATION: "Climate compensation for poorer countries",
}

SURVEY_LONG_LABELS: dict[ClimatePolicyID, str] = {
    ClimatePolicyID.RENEWABLE_ENERGY: "Accelerate the roll-out of renewable energy production, (e.g. more offshore and onshore wind parks)",
    ClimatePolicyID.BAN_FOSSIL_FUEL: "Ban new oil/gas/coal licenses",
    ClimatePolicyID.BAN_PETROL_CARS: "Ban the sale of new petrol cars by no later than 2030",
    ClimatePolicyID.GREEN_HOUSING: "Mandate that all new housing developments should have non-fossil fuel heating systems, roof-top solar panels, high-level of insulation",
    ClimatePolicyID.CARBON_TAX: "Impose a carbon tax on fossil fuel sale and distribute the tax revenues to the public (i.e. carbon fee and dividend)",
    ClimatePolicyID.CLIMATE_COMPENSATION: "Compensate people in other countries, who are impacted by climate change",
}