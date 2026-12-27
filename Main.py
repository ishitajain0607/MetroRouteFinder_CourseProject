# Time has been converted to completely minutes for simplification while solving d problem
# After the conversion of data, it is easier to handle the time part as adding and subtracting time becomes easier so I am using these conversion functions.

def convert_to_mins(time):
    l= time.split(':')
    return int(l[0])*60+ int(l[1])

def convert_to_standard(mins):
    hour= mins//60
    min= mins%60
    string_hour= str(hour)
    string_min= str(min)
    if len(string_hour)==1:
        string_hour='0'+string_hour
    if len(string_min)==1:
        string_min='0'+string_min
    return string_hour+':'+string_min

# Useful algorithm used later to find next metro
# Very Similar to binary search- as covered in class- Increases efficiency by removing linear checking

def next_greater(arr, x):
    low, high = 0, len(arr)-1
    ans = None
    while low<=high:
        mid= low+ (high-low)//2
        if arr[mid]>x:
            ans= arr[mid]
            high= mid-1
        else:
            low=mid+1
    
    return ans

#add invalidity file checks

#Function to create data structures from the given txt file to store metro data in a convenient format for us
def store_data(f_name):
    total_time= {}
    stations= {}
    intersections= {}
    connections= {}
    f=open(f_name, 'r')
    speed= int(f.readline().split('-')[1].strip())
    start_time= f.readline().split('-')[1].strip()
    end_time= f.readline().split('-')[1].strip()
    peak_hours_data= f.readline().split('-')[1].split('|')
    off_peak_frequency= int(f.readline().split('-')[1].strip())
    peak_frequency= int(f.readline().split('-')[1].strip())
    peak_hours=[]
    for val in peak_hours_data:
        l= val.split(', ')
        peak_hours.append((l[0].strip(), l[1].strip()))
    def func(tup):
        return tup[0]
    peak_hours.sort(key=func)
    index=0
    curr_time=convert_to_mins(start_time)
    time_list= []
    end= convert_to_mins(end_time)
    peak=False
    while curr_time<end:
        time_list.append(curr_time)
        if curr_time>=convert_to_mins(peak_hours[index][0]) and curr_time<convert_to_mins(peak_hours[index][1]):
            peak=True
            curr_time+=peak_frequency
        else:
            if peak and index!=len(peak_hours)-1:
                index+=1
            peak=False
            curr_time+=off_peak_frequency
    f.readline()
    for val in peak_hours_data:
        l= val.split(',')
        peak_hours.append((l[0], l[1]))
    content= f.read()
    f.close()
    metro_data= content.split('\n\n')
    for metroline in metro_data:
        sum=0
        station_data= metroline.split('\n')
        lineName= station_data[0].lower()
        for station in station_data[1:]:
            l= station.split(', ')
            name= l[0].lower()
            time= int(l[1])
            sum=sum+time
            if name not in stations:
                stations[name]= {lineName: sum}
            else:
                for stationline in stations[name]:
                    s= frozenset([stationline, lineName])
                    if s not in intersections:
                        intersections[s]= [name]
                    else:
                        intersections[s].append(name)
                stations[name][lineName]= sum
        total_time[lineName]=sum
    for CONN in intersections:
        tup= tuple(CONN)
        if tup[0] not in connections:
            connections[tup[0]]= [tup[1]]
        else:
            connections[tup[0]].append(tup[1])
        if tup[1] not in connections:
            connections[tup[1]]= [tup[0]]
        else:
            connections[tup[1]].append(tup[0])
    return stations,intersections, connections, time_list, total_time, speed


# This is an algorithm 
def find_next_metro(curr_time, startStation, endStation, line):
    additional_time= Stations[endStation][line]-Stations[startStation][line]
    if additional_time>0:
        startPoint_Gap= Stations[startStation][line]
        if next_greater(time_list, curr_time-startPoint_Gap)!=None and next_greater(time_list, curr_time-startPoint_Gap)+abs(startPoint_Gap)<=time_list[-1]:
            return next_greater(time_list, curr_time-startPoint_Gap)+startPoint_Gap
    else:
        end_Point_Gap= total_time[line]-Stations[startStation][line]
        if next_greater(time_list, curr_time-end_Point_Gap)!=None and next_greater(time_list, curr_time-end_Point_Gap)+abs(end_Point_Gap)<=time_list[-1]:
            return next_greater(time_list, curr_time-end_Point_Gap)+abs(end_Point_Gap)
    return None

#this finds all shortest paths using mapBWlines
def lines_to_travel_on(graph, start, end):
    queue = [[start]]
    visited = set([start])
    shortest_paths = []
    shortest_length = None

    while queue:
        path = queue.pop(0)
        node = path[-1]

        if node == end:
            if shortest_length is None:
                shortest_length = len(path)
            if len(path) == shortest_length:
                shortest_paths.append(path)
            else:
                break
            continue

        for neighbor in graph[node]:
            if neighbor not in visited or neighbor == end:
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)

        visited.add(node)
    return shortest_paths, shortest_length

def find_and_reduce(Station1, Station2):
    final_paths= []
    shortest=None
    for line1 in Stations[Station1]:
        for line2 in Stations[Station2]:
            data, length= lines_to_travel_on(mapBWlines, line1, line2)
            if shortest==None or shortest>length:
                shortest=length
                final_paths=data
            elif shortest==length:
                final_paths.extend(data)
    return final_paths  

#Generates multiple possible jouneys for a given path (defined by lines chosen) 
def allocate_interchange_points(path):
    all_steps= []
    for i in range(len(path) - 1):
        line1= path[i]
        line2= path[i + 1]
        key = frozenset((line1, line2))

        step_options = []
        if key in InterchangePoints:
            for station in InterchangePoints[key]:
                step_options.append((line1, line2, station))
        else:
            step_options.append((line1, line2, None))

        all_steps.append(step_options)

    results = [[]] 

    for step_list in all_steps:
        new_results=[]
        for existing in results:
            for option in step_list:
                new_results.append(existing + [option])
        results=new_results
    return results

#Allocates interchange point to each path
def allocate_interchange_point_each_path(Station1, Station2):
    possible_interchanges= []
    for path in find_and_reduce(Station1, Station2):
        l= allocate_interchange_points(path)
        for index in range(len(l)):
            l[index].insert(0, (None, path[0], Station1))
            l[index].append((path[-1], None, Station2))
        possible_interchanges.extend(l)
    return possible_interchanges

#Calculates time for a given journey
def calculate_time(l):
    total_time= 0
    prev_station= l[0][2]
    for currline, nextline, curr_station in l[1:]:
        time_taken= Stations[curr_station][currline]-Stations[prev_station][currline]
        total_time+=abs(time_taken)
        prev_station= curr_station
    return total_time

def min_Journey(start, end):
    return min(allocate_interchange_point_each_path(start, end), key=calculate_time)

def fare(journey):
    speed_in_km_min= Speed/60
    time= calculate_time(journey)
    distance= time*speed_in_km_min
    if 0<distance<=2:
        return 11
    elif 2<distance<=5:
         return 21
    elif 5<distance<=12:
        return 32
    elif 12<distance<=21:
        return 43
    elif 21<distance<=32:
        return 54
    else:
        return 64

def menu_JourneyPlanner():
    messages=[]
    while True:
        start= input('Start Station: ').lower().strip()
        if start in Stations:
            break
        else:
            print('Please enter correct station again.')
    while True:
        end= input('End Station: ').lower().strip()
        if end in Stations:
            break
        else:
            print('Please enter correct station again.')
    while True:
        try:
            currentTime= input("24 Hour Clock- What is the time right now? (HH:MM)").strip()
            currentTime= convert_to_mins(currentTime)
            break
        except:
            print("Incorrect Time Format. Please enter again.")
    if currentTime<time_list[0] or currentTime>time_list[-1]:
        print("No Service Availbale\n")
    elif start==end:
        print("\nJourney Planner\n")
        print("You are at your destination.")
    else:
        journey= min_Journey(start, end)
        start_station= journey[0][2]
        start_line= journey[0][1]
        messages=[f'Start at {start_station.title()} ({start_line.title()})']
        prev_station= start_station
        first_next_metro=None
        for curr_line, next_line, station in journey[1:]:
            currentTime= find_next_metro(currentTime, prev_station, station, curr_line)
            if first_next_metro==None:
                first_next_metro=currentTime
            if currentTime==None:
                print("Oopsie. We can't help you as by the time you reach metro service will shut down :(")
                messages=[]
                break
            messages.append(f'Next {curr_line} metro at {convert_to_standard(currentTime)}')
            currentTime+= abs(Stations[station][curr_line]- Stations[prev_station][curr_line])
            if currentTime>time_list[-1]:
                print("Oopsie. We can't help you as the time you reach metro service will shut down :(")
                messages= []
                break
            messages.append(f'Arrive at {station.title()} at {convert_to_standard(currentTime)}')
            end_time=currentTime
            if next_line:
                messages.append(f'Tranfer to {next_line}')
            prev_station= station
        if messages:
            print("\nJourney Planner\n")
            for message in messages:
                print(message)
            print("Total Time: ", end_time-first_next_metro, "minutes")
            print("Total fare: Rs.", fare(journey))
    print()

def menu_Next_Metro():
    # This is slighly different from what was given in the assignment as the direction in which metro is travelling
    # also decides the timing
    print('Next Metro Finder')
    print('Lines: ', end='')
    print(', '.join(total_time.keys()))
    while True:
        try:
            Line= input('Enter line: ').lower().strip()
            if Line not in total_time:
                raise AssertionError
            break
        except:
            print('Line not in metro list.Try again.')
            continue
    while True:
        try:
            Station= input('Enter station: ').lower().strip()
            if Station not in Stations:
                raise AssertionError
            if Line not in Stations[Station]:
                raise AssertionError
            break
        except:
            print('Incorrect Station. Try Again')
    while True:
        try:
            inp= input('Current time: ').strip()
            current_time= convert_to_mins(inp)
            if current_time< time_list[0] or current_time>time_list[-1]:
                print('No service avaiable\n')
                return 
            break
        except:
            print('Invalid Input. Please try again')
    while True:
        try:
            next_Station= input('Towards which station(to specify direction): ').lower().strip()
            if next_Station not in Stations:
                raise AssertionError
            if Line not in Stations[next_Station]:
                print('Next station not on line.')
                raise AssertionError
            break
        except:
            print('Invalid Station. Please try again.')
    time= find_next_metro(current_time, Station, next_Station, Line)
    if time==None:
        print('No service available\n')
        return
    else:
        print(f'Next metro at {convert_to_standard(time)}')
    print('Subsequent metros at: ', end= '')
    while True:
        time=find_next_metro(time, Station, next_Station, Line)
        if time==None:
            break
        else:
            print(convert_to_standard(time), end=' ')
    print()
    print()

Stations, InterchangePoints, mapBWlines, time_list,total_time, Speed= store_data('metro_data.txt')
#Use of different data structures obtained from file data

# 1) Here the data structure Stations is a nested dictionary.
# 2) It tells us which lines the stations lies on in the first nesting
# 3) And in the second nesting it tells us time from start point(as in data) (Metros still run in both dirns.)

# 1) Here the data struct MapBw Lines in a dictionary containing lists as values
# 2) It records which lines each line is connected to

# 1) Interchange Points is a dictionary with key as a frozenset (because keys have to be immutable), the frozen set has 2 elements i.e. Line1 and Line 2, it stores all interchange points b/w 2 lines.

# time_list is a list recording times in mins noting when trains are arriving at start points

# total_time is a dictionary recording the total time length of the line means the time b/w start and end of the line  

# Menu Driven Program
print("Welcome to Delhi Metro Navigator!")
print("Enter 1 for finding next metro.")
print("Enter 2 for ride jouney planner.")
print("Enter 3 to exit.")
while True:
    inp= input('Enter number (mode):').strip()
    print()
    if inp=='1':
        menu_Next_Metro()
    elif inp=='2':
        menu_JourneyPlanner()
    elif inp=='3':
        break
    else:
        print("Invalid Input, Try again")
        continue
