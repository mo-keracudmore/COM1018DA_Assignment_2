"""Roof Slates"""

from math import ceil

INCH_TO_CM: float = 2.54

SLATE_SIZES: dict[int, dict[str, int]] = {
    1: {"height_in": 24, "length_in": 12},
    2: {"height_in": 18, "length_in": 10},
    3: {"height_in": 16, "length_in": 8},
}

# Vertical overlap is 75mm - using cm here as that is the unit used in calculation
VERTICAL_OVERLAP_CM: float = 7.5


def validate_user_dimension(prompt_message: str) -> float | None:
    """Get and validate roof dimensions from the user."""

    # While loop to repeatedly prompt the user until input is valid or user quits
    while True:
        # Stored as a string & whitespace removed to allow decimal place check without errors
        raw_dimension: str = input(prompt_message).strip()

        if raw_dimension.lower() == "quit":
            return None

        # Find the index value of the decimal point from the end of string
        decimal_index: int = raw_dimension[::-1].find(".")

        try:
            # Convert str input to float value for validation checks
            dimension: float = float(raw_dimension)

            if dimension < 1.0:
                print("Please enter a value greater than or equal to 1.0.\n")

            elif decimal_index != 1:
                print("Please enter a value with 1 decimal place.\n")
            else:
                return dimension
        except ValueError:
            print("A numeric value is required.\n")


def get_slate_size() -> int | None:
    """Get and validate the slate size from the user."""

    # While loop to repeatedly prompt the user until input is valid or user quits
    while True:
        # Stored as a string & whitespace removed to allow validation without errors
        slate_size: str = input(
            "Enter size of slate required (1, 2 or 3) or 'quit' to exit.\n"
            "\t1 - 24 x 12 inches\n"
            "\t2 - 18 x 10 inches\n"
            "\t3 - 16 x 8 inches\n"
            "Enter 1, 2 or 3 : "
        ).strip()

        if slate_size.lower() == "quit":
            return None

        elif slate_size not in ["1", "2", "3"]:
            print("Invalid slate size. Please enter 1, 2 or 3.\n")

        elif slate_size in ["1", "2", "3"]:
            return int(slate_size)


def calculate_slates_required(
    roof_length: float, roof_height: float, slate_size: int
) -> tuple[int, int, dict[str, int]]:
    """Converts the roof and slate dimensions to cm. Calculates the number of slates required."""

    # Convert the roof dimensions from m to cm
    roof_length_cm: float = roof_length * 100
    roof_height_cm: float = roof_height * 100

    # Get the slate measurements and convert from inches to cm
    slate: dict[str, int] = SLATE_SIZES[slate_size]
    slate_length_cm: float = slate["length_in"] * INCH_TO_CM
    slate_height_cm: float = slate["height_in"] * INCH_TO_CM

    # Calculate horizontal & vertical slates - ceil method used to round up value to nearest integer
    # Overlap calculated in vertical slates only
    num_slates_horizontal: int = ceil(roof_length_cm / slate_length_cm)
    num_slates_vertical: int = ceil(
        (roof_height_cm - VERTICAL_OVERLAP_CM) / (slate_height_cm - VERTICAL_OVERLAP_CM)
    )

    return num_slates_vertical, num_slates_horizontal, slate


def display_slate_requirements(
    roof_length: float,
    roof_height: float,
    rows: int,
    slates_per_row: int,
    slate_dimensions: dict[str, int],
) -> None:
    """Display the slate requirements for the roof."""
    print(
        "\n"
        f"Roof length = {roof_length} metres.\n"
        f"Roof height = {roof_height} metres.\n"
        f"{rows} rows x {slates_per_row} slates.\n"
        f"{rows * slates_per_row} {slate_dimensions['height_in']} x {slate_dimensions['length_in']} inches slates required."
    )


def main() -> None:
    roof_length = validate_user_dimension("Enter roof length (metres - to 1 dp) : ")
    if roof_length is None:
        return

    roof_height = validate_user_dimension("Enter roof height (metres - to 1 dp) : ")
    if roof_height is None:
        return

    slate_size = get_slate_size()
    if slate_size is None:
        return

    rows, slates_per_row, slate_dimensions = calculate_slates_required(
        roof_length, roof_height, slate_size
    )

    display_slate_requirements(
        roof_length, roof_height, rows, slates_per_row, slate_dimensions
    )


if __name__ == "__main__":
    main()
