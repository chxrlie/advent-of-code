def main():
    # Set starting position to 50
    current_position = 50
    zero_count = 0
    upper = 100 
    # Read data from the input file and split it into lines
    data = open("2025/day01/data/input.txt").read()
    dataList = data.splitlines()

    # Process each line in the dataList
    for line in dataList:
        # Process each line here
        direction = line[0] # Extract the direction from the first character of the line
        distance = int(line[1:]) # Extract the distance from the remaining characters of the line
        if direction == "R":
            # Process the line with direction "R"
            current_position = (current_position + distance) % upper    # Update the current position using modulo to wrap around the upper limit
        else:
            # Process the line with direction other than "R" most likey "L" :)
            current_position = (current_position - distance) % upper    # Update the current position using modulo to wrap around to the upper limit
        if current_position == 0:
            zero_count += 1 # increase the zero_count
    print("Number of times the current position is 0:", zero_count)

main()