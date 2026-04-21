📅 Greedy Appointment Scheduler
📌 Project Title
Greedy Based Appointment Scheduling System

📖 Introduction
The Greedy Appointment Scheduler is a program that selects the maximum number of non-overlapping appointments from a given list of appointments. Each appointment has a start time and finish time.

The system uses the Greedy Algorithm (Activity Selection Strategy) to efficiently schedule appointments without conflicts.

🎯 Objective
To implement the Greedy Algorithm concept practically.

To select maximum non-overlapping appointments.

To demonstrate Activity Selection Problem in real-world scheduling.

❓ Problem Statement
Given n appointments with start and finish times, select the maximum number of appointments such that no two appointments overlap.

🧠 Algorithm Used
Greedy Strategy:
Sort all appointments based on their finish time (ascending order).

Select the first appointment.

For each next appointment:

If start_time >= last_selected_finish_time

Then select it.

Repeat until all appointments are checked.

⚙️ Methodology
Input appointment details (start & finish time).

Sort appointments by finish time.

Apply greedy selection rule.

Display selected appointments.

⏱ Time Complexity
Sorting: O(n log n)

Selection: O(n)

Overall: O(n log n)

🛠 Technologies Used
Programming Language: C++

Concept: Greedy Algorithm

Compiler: VS Code 
<img width="1920" height="1032" alt="Screenshot 2026-04-21 145842" src="https://github.com/user-attachments/assets/7637aaeb-0032-4257-b297-23d78ce6ede9" />
<img width="1920" height="1032" alt="Screenshot 2026-04-21 145812" src="https://github.com/user-attachments/assets/b8746f35-9338-41c3-b1d0-89be7058abcb" />
<img width="734" height="589" alt="Screenshot 2026-04-21 145747" src="https://github.com/user-attachments/assets/9535659b-6d52-45fd-853b-a9297d26a5fd" />

