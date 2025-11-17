def generate_square_path(center, initial_side_length, expansion_step, num_squares, step):



    # Center - Coordinate where payload lands
    # initial_side_length - Side length of the innermost square (meters)
    # expansion_step - Increase in side length for each subsequent square (meters)
    # num_squares - Total number of squares to generate
    # step - Distance between each look-ahead point on the path (tune based on desired path - can be feedback controlled bsaed on SLAM readings) 
    cx, cy = center
    points = []
    
    # Track the last position
    last_x = None
    last_y = None

    for n in range(num_squares):
        # Calculate the side length for this square
        side = initial_side_length + n * expansion_step * 2

        # Bottom-left corner of this square
        x_start = cx - side / 2
        y_start = cy - side / 2

        # If not the first square, add connecting path from last point to new start
        if last_x is not None:
            dx, dy = x_start - last_x, y_start - last_y
            dist = (dx**2 + dy**2)**0.5
            num_steps = max(1, int(dist // step))
            for s in range(1, num_steps + 1):
                px = round(last_x + dx * (s / num_steps), 2)
                py = round(last_y + dy * (s / num_steps), 2)
                if not points or (px, py) != points[-1]:
                    points.append((px, py))

        # Define corners (clockwise)
        corners = [
            (x_start, y_start),  # bottom-left
            (x_start + side, y_start),  # bottom-right
            (x_start + side, y_start + side),  # top-right
            (x_start, y_start + side),  # top-left
            (x_start, y_start)  # back to bottom-left
        ]

        # Trace along each side and record points every "step" meters
        for i in range(4):
            x1, y1 = corners[i]
            x2, y2 = corners[i + 1]
            dx, dy = x2 - x1, y2 - y1
            dist = (dx**2 + dy**2)**0.5
            num_steps = max(1, int(dist // step))
            for s in range(num_steps + 1):
                px = round(x1 + dx * (s / num_steps), 2)
                py = round(y1 + dy * (s / num_steps), 2)
                if not points or (px, py) != points[-1]:
                    points.append((px, py))
        
        # Update last position (ends at bottom-left corner which is intial start)
        last_x, last_y = x_start, y_start

    return points

# --- Example usage ---
path_points = generate_square_path(
    center=(0, 0),
    initial_side_length=2,
    expansion_step=2,
    num_squares=3,
    step=0.5
)

# Print points for Desmos Testing
for x, y in path_points:
    print(f"({x}, {y})")