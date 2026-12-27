**AIM**: <br>
To find upcoming metro times, and plan journeys with the fewest line changes, choosing the shortest riding time among those routes.


**DEFINITIONS** : <br>
- Start time/end time: when the first and last metros leave a line's origin. Metros run in both directions. So both ends can be considered origins
- Peak hours: Time Periods when metros leave the origin more often
- Peak/off-peak interval: Minutes between departures during and outside peak hours


**ASSUMPTIONS MADE** : <br>
1) Walk time between platforms is strictly greater than 0 min but less than 1 min. <br>
2) Blue Line-4 or Blue Extension is taken to be another metro line. <br>
3) A similar thing has been implemented for green line as green main and green extension. <br>
4) Change in Frequency: (Please look at this this is VIP) <br>

I have also taken destination station into consideration. Since direction in whcih train is headed also matters. So I need two points stated and end to define the direction.

- If frequency changes from freq1 to freq2 at starting station from startTime
- The changes will be only visible for a station t time away , at startTime+t.
- This is because I am assuming I am sending trains from the starting point at a certain frequency which is ultimately reaching other stations on that line.
- So the change in frequency will take time to propogate. Basically it travels with the train.

5) For input of current time only 24 hour clock inputs are allowed.

NOTE: Travel time is calculated from first_metro_time (the time when u catch first metro). It is as in the assignment.
It it not from user's start time. 


**INPUT FILE FORMAT**: <br>
The first six lines must be in this order:
___________________________________________
Speed(in km/hr)- 32 <br>
Start Time-06:00 <br>
End Time-23:00 <br>
Peak Hours-08:00, 10:00|17:00, 19:00<br>
Off Peak Frequency-8 <br>
Peak Frequency-4
__________________________________________

The "Frequency" values are intervals in minutes, and | separates peak periods.

Then comes a blank line, followed by one block per metro line, with blocks separated by blank lines. Each block has the line name, then each station with its travel time in minutes from the previous one:
__________________________________________
Blue Extension <br>
Yamuna Bank, 0 <br>
Laxmi Nagar, 3 <br>
Nirman Vihar, 3 <br>
Preet Vihar, 2 <br>
Karkardooma, 2 <br>
Anand Vihar ISBT, 2 <br>
Kaushambi, 2 <br>
Vaishali, 3 <br>
__________________________________________

**SOURCE OF THE DATA IN THE CODE**: <br>
1) Data has been taken from DMRC website: https://delhimetrorail.com/ <br>
2) Since, data gets updated in real-time these are just values taken on 22/11/2025 (morning), it may not be possible to check time data <br>
Rest the data for lines has been taken from DMRC's site itself. All the naming conventions are absolutely the same. <br>

**INSTRUCTIONS TO RUN THE CODE**:
Main Menu
1) Click on run <br>
2) Enter mode: 1,2 or 3 <br>
3) If 1 is entered then it takes you to the next metro finder <br>
4) If 2 is selected then it takes you to the ride journey planner <br>
5) If 3 is selected then it exits the program <br>

Using the journey planner
1) Enter station (Station must be in data or it will ask you to re-enter)
2) Enter final station (Station must be in data or it will ask you to re-enter)
3) Enter current time

If journey is not possible and time extends beyond end time train stops
In case current time is not between start and end times it will print no service available for both programs

**ERROR HANDLING**:
if any mode other than 1, 2 or 3 is entered <br>
Using the next metro finder <br>
a) Enter line <br>
b) Enter station <br> 
c) Enter current time <br>
d) Enter next station <br>

Both the stations must be on give line or it will ask you to reenter (Error is handled) <br>
Similarly current time must be of 24 hr clock format HH:MM (If not u are prompted to re-enter) <br>

**WORKING OF THE CODE**:

```mermaid
flowchart TD
    A["metro_data.txt"] --> B["store_data: read and preprocess once"]
    B --> S["Nested Dictionary Stations: station -> line -> minutes from line start"]
    B --> I["Dictionary with sets as keys and lists as values intersections: which stations join two lines"]
    I --> M["Dictionary connections: which lines a line connects to"]
    B --> T["Sorted array: time_list: departure times from line start (sorted)"]
    B --> L["Dictionary: total_time: line -> end-to-end minutes"]
    B --> V["Speed"]

    S & T & L --> Q{"User's choice"}

    Q -->|Next Metro| N1["Input line, station, current time, towards station"]
    N1 --> D{"Direction of travel?"}
    D -->|Forward| F["offset = station's minutes from line start"]
    D -->|Opposite| R["offset = total_time − station's minutes"]
    F & R --> N3["Current time − offset"]
    N3 --> N4["Binary search time_list for the next departure"]
    N4 --> N5["Departure + offset = metro time at station"]

    Q -->|Journey Planner| J1["Input start station, end station, current time"]
    J1 --> J2["BFS on connections: fewest-change line routes"]
    M --> J2
    J2 --> J3["Use intersections to try all interchange combinations"]
    I --> J3
    J3 --> J4["Pick least riding time"]
    J4 --> J5["Find train timings for each leg (same offset method)"]
    J5 --> J6["Show route, total time and fare"]
    V --> J6
```
