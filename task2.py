import turtle
import math


def koch_curve(t, length, level):
    """
    Draw a Koch curve using recursion.
    
    Args:
        t: Turtle object
        length: Length of the line segment
        level: Recursion level (0 = straight line)
    """
    if level == 0:
        # Base case: draw a straight line
        t.forward(length)
    else:
        # Recursive case: divide into 4 segments with 60-degree angles
        length /= 3.0
        
        # First segment
        koch_curve(t, length, level - 1)
        
        # Turn left 60 degrees
        t.left(60)
        
        # Second segment
        koch_curve(t, length, level - 1)
        
        # Turn right 120 degrees
        t.right(120)
        
        # Third segment
        koch_curve(t, length, level - 1)
        
        # Turn left 60 degrees
        t.left(60)
        
        # Fourth segment
        koch_curve(t, length, level - 1)


def koch_snowflake(t, length, level):
    """
    Draw a Koch snowflake (three Koch curves forming a triangle).
    
    Args:
        t: Turtle object
        length: Length of each side of the triangle
        level: Recursion level
    """
    for _ in range(3):
        koch_curve(t, length, level)
        # Turn right 120 degrees to form equilateral triangle
        t.right(120)


def main():
    """Main function to create and display the Koch snowflake."""
    # Get recursion level from user
    while True:
        try:
            level = int(input("Enter the recursion level for Koch snowflake (0-7 recommended): "))
            if level < 0:
                print("Please enter a non-negative integer.")
                continue
            if level > 7:
                print("Warning: High recursion levels may take a long time to render.")
                confirm = input("Continue anyway? (yes/no): ").lower()
                if confirm not in ['yes', 'y']:
                    continue
            break
        except ValueError:
            print("Invalid input. Please enter an integer.")
    
    # Set up the turtle screen
    screen = turtle.Screen()
    screen.title(f"Koch Snowflake - Recursion Level {level}")
    screen.bgcolor("white")
    screen.setup(width=800, height=800)
    
    # Create and configure the turtle
    t = turtle.Turtle()
    t.speed(0)  # Fastest drawing speed
    t.color("blue")
    t.pensize(1)
    
    # Position the turtle to center the snowflake
    # Calculate starting position based on screen size
    side_length = 300
    
    # Move to starting position
    t.penup()
    t.goto(-side_length / 2, side_length / (2 * math.sqrt(3)))
    t.pendown()
    
    # Draw the Koch snowflake
    print(f"Drawing Koch snowflake with recursion level {level}...")
    koch_snowflake(t, side_length, level)
    print("Drawing complete!")
    
    # Hide the turtle and display the result
    t.hideturtle()
    
    # Keep the window open
    print("Click on the window to close it.")
    screen.exitonclick()


if __name__ == "__main__":
    main()
