import os
# Custom pseudorandom number generator with a random initial seed
class PRNG:
    def __init__(self, seed=None):
        # Use a truly random seed if no seed is provided
        if seed is None:
            seed = int.from_bytes(os.urandom(4), 'big')  # Generate a random 32-bit integer
        self.state = seed

    def randint(self, low, high):
        # Simple linear congruential generator (LCG)
        self.state = (1103515245 * self.state + 12345) % (2**31)
        return low + (self.state % (high - low + 1))

# Generate logistics dataset
def generate_logistics_dataset(num_warehouses=100, max_packages=1000, seed=None):
    """Generates a logistics dataset with a random or specified seed."""
    prng = PRNG(seed)  # Initialize PRNG with the seed or a random one
    data = []
    for i in range(1, num_warehouses + 1):
        warehouse_id = f"WH-{str(i).zfill(3)}"
        priority_level = prng.randint(1, 5)
        package_count = prng.randint(0, max_packages)
        data.append([warehouse_id, priority_level, package_count])
    return data

# Save dataset to a CSV file
def save_to_csv(data, file_name):
    """Saves the dataset to a CSV file."""
    with open(file_name, "w") as file:
        # Write the header
        file.write("Warehouse_ID,Priority_Level,Package_Count\n")
        # Write each row
        for row in data:
            file.write(",".join(map(str, row)) + "\n")


######### YOUR CODE GOES HERE ---  You shoud define here two_level_sorting and the 3 sorting functions

### Your three sorting functions should have global variable named as counter. So do not return it.
counter = 0

def bubble_sort(array, key=lambda x:x):
    """This sorting mechanism start at the beginning of the array , compare each pair of adjacent elements and if they are in the wrong place , it will swap otherwise anything change and
    go on the next pair.In this process it takes the biggest one to the last index and does the same with all the others until finish the process"""
    global counter
    for i in range(len(array) - 1, 0, -1):
        for j in range(i):
            if key(array[j]) > key(array[j + 1]):
                array[j], array[j + 1] = array[j + 1], array[j]
            counter += 1
    return array

def merge_sort(array,key=lambda x:x):
    """Divide the dataset into two equal halves(if dataset's length is odd then right is one more)and do it again recursively until subset have one element and then merge them with compare
    the smallest unmerged items from each subset and add the smaller one to the result and repeat until all items are merged into a single ordered dataset."""
    global counter
    if len(array) <= 1:
        return array.copy()
    else:
        left_half = merge_sort(array[:(len(array) // 2)],key=key)
        right_half = merge_sort(array[(len(array) // 2):],key=key)
        result = []
        i, j = 0, 0
        while i < len(left_half) and j < len(right_half):
            if key(right_half[j]) < key(left_half[i]):
                result.append(right_half[j])
                j += 1
                counter += 1
            else:
                result.append(left_half[i])
                i += 1
        while i < len(left_half):
            result.append(left_half[i])
            i += 1
        while j < len(right_half):
            result.append(right_half[j])
            j += 1

        return result

def quick_sort(array,key=lambda x:x):
    """Select the pivot(middle element) from the dataset and divide to two groups(smaller than and larger than the pivot) and do it recursively.Finally,combine the sorted smaller group,
     pivot group and sorted larger group"""
    global counter
    if len(array) <= 1:
        return array.copy()
    else:
        counter += 1
        pivot = array[len(array)// 2]
        pivot_list = []
        for item in array:
            if key(item) == key(pivot):
                pivot_list.append(item)
        smaller_group = []
        for element in array:
            if key(element) < key(pivot):
                smaller_group.append(element)
        larger_group = []
        for number in array:
            if key(number) > key(pivot):
                larger_group.append(number)
        larger_half = quick_sort(larger_group,key=key)
        smaller_half = quick_sort(smaller_group,key=key)
        last_array = smaller_half + pivot_list + larger_half

        return last_array


def two_level_sorting(sorting_function, data):
    """Function that performs the counts to be obtained during processing and provides two-level sorting in desired sorting algorithm"""
    global counter
    counter = 0
    data_for_algorithm = data.copy()
    for piece_of_data in data_for_algorithm:#handle the string formatted number problem("2"-->2)
        if piece_of_data[1] != int:
            piece_of_data[1] = int(piece_of_data[1])
        if piece_of_data[2] != int:
            piece_of_data[2] = int(piece_of_data[2])
    sorted_data = sorting_function(data_for_algorithm, key=lambda x: x[1]) #Sort with looking priority level
    first_desired_number = counter
    counter = 0
    two_level_sorted_data = []
    #this loops for taking in a group which have same priority levels and sort with second parameter
    priority_levels = []
    for part_of_data in sorted_data:
        priority_levels.append(part_of_data[1])
    unique_priority_levels = set(priority_levels) #this is for preventing the duplicate priority level
    list_of_unique_priority_levels = list(unique_priority_levels)
    for priority_level in list_of_unique_priority_levels:
        priority_group = []
        for part_of_data in sorted_data:
            if part_of_data[1] == priority_level:
                priority_group.append(part_of_data)
        sorted_group = sorting_function(priority_group, key=lambda x: x[2])#sort with looking package_count
        two_level_sorted_data.extend(sorted_group)
    second_desired_number = counter

    return two_level_sorted_data, first_desired_number, second_desired_number
#########

def write_output_file(
    bubble_sorted, merge_sorted, quick_sorted,
    bubble_sort_pl_iterations, merge_sort_pl_counter, quick_sort_pl_counter,
    bubble_sort_pc_iterations, merge_sort_pc_counter, quick_sort_pc_counter,
    merge_check, quick_check
):
    """Write sorted results and comparisons to the output file."""
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as file:
        file.write("=== Bubble Sorted Results ===\n")
        # file.write(bubble_sorted.to_string() + "\n\n")
        file.write("Warehouse_ID  Priority_Level  Package_Count\n")
        file.write("-" * 40 + "\n")
        for row in bubble_sorted:
            file.write(f"{row[0]:<12}  {row[1]:<14}  {row[2]:<13}\n")
        file.write("\n")
        file.write("=== Comparison Results ===\n")
        if merge_check:
            file.write("Merge and Bubble sorts are identical.\n")
        else:
            file.write("Merge and Bubble sorts differ.\n")
        
        if quick_check:
            file.write("Quick and Bubble sorts are identical.\n")
        else:
            file.write("Quick and Bubble sorts differ.\n")
        
        file.write("\n=== Sort Performance Metrics ===\n")
        file.write(f"Bubble priority sort iteration count: {bubble_sort_pl_iterations}\n")
        file.write(f"Merge priority sort n_of right array is smaller than left: {merge_sort_pl_counter}\n")
        file.write(f"Quick priority sort recursive step count: {quick_sort_pl_counter}\n\n")
        
        file.write(f"Bubble package count sort iteration count: {bubble_sort_pc_iterations}\n")
        file.write(f"Merge package count n_of right array is smaller than left: {merge_sort_pc_counter}\n")
        file.write(f"Quick package count sort recursive step count: {quick_sort_pc_counter}\n")
    
    print(f"Results written to {OUTPUT_FILE}")
    
if __name__ == "__main__":
    # File paths and dataset size
    # Specify paths for input and output files
    INPUT_FILE = "sort_input.csv"  # Path where the generated dataset will be saved
    OUTPUT_FILE = "sort_output.txt"  # Path where the sorted results and metrics will be saved
    SIZE = 100  # Number of warehouses in the dataset

    # Generate the dataset
    dataset = generate_logistics_dataset(SIZE, max_packages=100)  # Generate a dataset with SIZE warehouses and max_packages packages
    
    # Save the generated dataset to the input file
    save_to_csv(dataset, INPUT_FILE)
    
    
    ###############################################################################################################
    # Perform sorting and counting operations
    # Sort using Bubble Sort and count iterations for Priority Level (_pl_) and Package Count (_pc_)
    bubble_sorted, bubble_sort_pl_iterations, bubble_sort_pc_iterations = two_level_sorting(bubble_sort, dataset)
    
    # Sort using Merge Sort and count recursive steps for Priority Level and Package Count
    merge_sorted, merge_sort_pl_counter, merge_sort_pc_counter = two_level_sorting(merge_sort, dataset)
    
    # Sort using Quick Sort and count recursive steps for Priority Level and Package Count
    quick_sorted, quick_sort_pl_counter, quick_sort_pc_counter = two_level_sorting(quick_sort, dataset)
    ###############################################################################################################
    
    
    # Comparisons
    # Check if Merge Sort results match Bubble Sort results
    merge_check = merge_sorted == bubble_sorted

    # Check if Quick Sort results match Bubble Sort results
    quick_check = quick_sorted == bubble_sorted

    # Write results and metrics to the output file
    write_output_file(
        bubble_sorted, merge_sorted, quick_sorted,
        bubble_sort_pl_iterations, merge_sort_pl_counter, quick_sort_pl_counter,
        bubble_sort_pc_iterations, merge_sort_pc_counter, quick_sort_pc_counter,
        merge_check, quick_check
    )


   
