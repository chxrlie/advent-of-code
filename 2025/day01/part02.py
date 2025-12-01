def main():
    # Set starting position to 50
    current_position = 50
    zero_count = 0
    upper = 100 # Set the upper limit to 100 (actually 99 but if it hits 100 it should wrap around to 0)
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
            for i in range(distance): # Iterate over the "distance"
                current_position = (current_position + 1) % upper # Increase the dial in steps of 1 using modulo to wrap around the upper limit 
                if current_position == 0:
                    zero_count += 1
        else:
            # Process the line with direction other than "R" most likey "L" :)
            for i in range(distance):
                current_position = (current_position - 1) % upper # Inverse of previous using modulo to wrap around to the upper limit
                if current_position == 0:
                    zero_count += 1
    print("Number of times the dial has hit position is 0:", zero_count)

main()