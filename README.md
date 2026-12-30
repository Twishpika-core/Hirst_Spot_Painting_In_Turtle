# Hirst Spot Painting in Turtle 🎨

A Python Turtle Graphics project that recreates a Hirst-inspired spot painting using a randomly selected colour palette.

## Preview

![Hirst Spot Painting](painting-preview.webp)

The program creates a colourful grid of 100 dots, arranged in 10 rows and 10 columns. Each dot is randomly assigned a colour from a custom RGB palette.

## How It Works

- **Turtle Graphics:** Python's `turtle` module draws the dots.
- **Colour palette:** `colorgram.py` was used to extract RGB values from a reference image.
- **Random colours:** Python's `random` module selects a colour for each dot.
- **Nested loops:** Two loops create the 10 × 10 dot grid.
- **Positioning:** The `start_pos()` function moves the turtle to the beginning of each new row.
- **Spacing:** Dots have a size of 20 and are spaced 50 units apart.

## Technologies and Concepts

- Python
- Turtle Graphics
- `random` module
- `colorgram.py`
- Functions and nested loops
- Lists and RGB tuples
- Turtle positioning

## Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/Twishpika-core/Hirst_Spot_Painting_In_Turtle.git
   ```

2. Open the project folder:

   ```bash
   cd Hirst_Spot_Painting_In_Turtle
   ```

3. (Optional) Install `colorgram.py` if you want to extract a colour palette again:

   ```bash
   pip install colorgram.py
   ```

4. Run the program:

   ```bash
   python main.py
   ```

5. Click the Turtle Graphics window to close it.

## Learning Outcome

This project was a practical exercise in using Python fundamentals to create visual output. It helped me practise functions, nested loops, randomisation, RGB colours, and coordinate positioning with Turtle Graphics.
