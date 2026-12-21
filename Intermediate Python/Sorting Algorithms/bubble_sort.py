"""
- Crea un bubble_sort por tu cuenta sin revisar el código de la lección.
- Modifica el bubble_sort para que funcione de derecha a izquierda, ordenando los números menores primero.
"""
#Sorts the list in place, from smallest to largest
def bubble_sort(random_list):
    #External cycle: each pass moves the largest remaining number to the end
    for outer_index in range(0, len(random_list) -1):
        #Internal cycle: compares neighbor pairs; the limit shrinks because the end is already sorted.
        for index in range(0, len(random_list) -1 - outer_index):
            #Saves the two neighboring values to compare them
            current = random_list[index]
            next_element = random_list[index + 1]
            #If the left value is greater, it must move to the right and swap the two values
            if current > next_element:
                random_list[index] = next_element
                random_list[index + 1] = current

    #Prints from the last position back to the first, from largest to smallest
    for position in range(len(random_list) -1, -1, -1):
        #Last value printed (position 0):
        if position == 0:
            print(random_list[position])
        #Print with a newline
        else:
            print(random_list[position], end=",")

#Unordered list
my_list = [18, -11, 68, 6, 32, 53, -2]
#Calls the function
bubble_sort(my_list)


