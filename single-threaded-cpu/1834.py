"""You are given n​​​​​​ tasks labeled from 0 to n - 1 represented by a 2D integer array tasks, where tasks[i] = [enqueueTimei, processingTimei] means that the i​​​​​​th​​​​ task will be available to process at enqueueTimei and will take processingTimei to finish processing.

You have a single-threaded CPU that can process at most one task at a time and will act in the following way:

If the CPU is idle and there are no available tasks to process, the CPU remains idle.
If the CPU is idle and there are available tasks, the CPU will choose the one with the shortest processing time. If multiple tasks have the same shortest processing time, it will choose the task with the smallest index.
Once a task is started, the CPU will process the entire task without stopping.
The CPU can finish a task then start a new one instantly.
Return the order in which the CPU will process the tasks.

1 <= tasks.length <= 10^5
tasks[i] = [enqueueTimei, processingTimei]
1 <= enqueueTimei, processingTimei <= 10^9

Brute force: Keep a counter variable for the time, and whenever the CPU is free, scan all the tasks, and if you find tasks that have an enqueue time before or at the current time, keep track of the one with the shortest duration, and if two tie, keep the smaller one. Run the task to completion, and then advance the counter to the counter + processingTime, and then scan again. So potentially you can scan n tasks every time, and you can also scan n times, so that's O(n^2). The way to improve this is to keep track of what you've been scanning. So if I have 2 tasks and I finish the first one and I'm at the 2nd task, I don't need to scan the entire array again for unfinished tasks, I should already know how many tasks I have left.

it's not guaranteed that enqueueTime of all the tasks will be in order, so you can have something like this: [6, 10], [5, 8], so you process [6, 10] first but when you process [5,8], that task is available to process earlier, and it should be picked because it has the shortest processing time. If I had somthing like [6,10] and [6, 10], I would choose the first one because even though they both become available at the same time and have the same processing time, the one with the smaller index gets priority. Once a task is started, that task is processed in full. So if I start processing that at time 6, I finish at 16, and then only can I start the other [6,10] and finish at time 26.

Since tasks come in order but they can only be started at a certain time and the CPU has a priority for which tasks can get started first, we need to use a priority queue to process the tasks. The heap should be ordered by the enqueue time

Whenever the CPU isn't busy, we want to give it the shortest task, so we should use a min heap, because it'll always have the shortest task at the root. When pushing tasks to the heap, we can't push every task all at once and let the heap figure out the shortest task, because the CPU could potentially sit idle for a very long time until it starts processing the shortest task, so we must sort by enqueue time to figure out when to push tasks. Also because we sorted and we need to keep track of index for the result, we can append the index to the list. Afterwards, we can begin and set the time to the shortest enqueue time, so the task at the front of the list because that's when the CPU is ready, and we can push this task to the heap, and since we already sorted by enqueue time, we don't need to push that field into the heap, since every task that goes in the heap will already be waiting to start. After popping this first taks, we increase the time by processingTime for that task and also append the index to the result, and then now we can append all the tasks from the tasks list that have enqueueTimes at the current time or before, and repeat the process. One thing to check is that if there are no tasks in the heap and there's no tasks ready to be pushed into the heap, we have to let the CPU sit idle, so we have to increase our time to the next enqueueTime. We keep repeating this until we've processed every single task, so when the length of the result is equal to the length of the tasks array, we stop. """

import heapq


class Solution:
    def getOrder(self, tasks: list[list[int]]) -> list[int]:
        for i, task in enumerate(tasks):
            task.append(i)

        tasks.sort(key = lambda t: t[0])

        res, heap = [], []
        i, time = 0, tasks[0][0]    # i keeps track of current task being added to queue

        while len(res) < len(tasks):
            while i < len(tasks) and time >= tasks[i][0]:
                heapq.heappush(heap, [tasks[i][1], tasks[i][2]])
                i += 1

            if heap:
                process_time, index = heapq.heappop(heap)   
                time += process_time
                res.append(index)
            else:
                time = tasks[i][0]
        
        return res
                
            







