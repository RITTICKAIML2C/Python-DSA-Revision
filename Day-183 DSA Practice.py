from collections import deque

class Solution:
    def maxTaskAssign(self, tasks, workers, pills, strength):
        tasks.sort()
        workers.sort()

        def can_assign(count):
            available = deque()
            pill_count = pills
            worker_index = len(workers) - count

            for task in tasks[:count]:
                while (
                    worker_index < len(workers)
                    and workers[worker_index] + strength >= task
                ):
                    available.append(workers[worker_index])
                    worker_index += 1

                if not available:
                    return False

                if available[-1] >= task:
                    available.pop()

                else:
                    if pill_count == 0:
                        return False

                    available.popleft()
                    pill_count -= 1

            return True

        left = 0
        right = min(len(tasks), len(workers))

        while left < right:
            mid = (left + right + 1) // 2

            if can_assign(mid):
                left = mid
            else:
                right = mid - 1

        return left




from collections import deque

class Solution:
    def maxTaskAssign(self, tasks, workers, pills, strength):
        tasks.sort()
        workers.sort()

        def can_assign(count):
            available = deque()
            pill_count = pills

            worker_index = len(workers) - 1
            minimum_worker = len(workers) - count

            for task in reversed(tasks[:count]):

                # Add workers who can complete this task
                # with a pill if necessary.
                while (
                    worker_index >= minimum_worker
                    and workers[worker_index] + strength >= task
                ):
                    available.append(workers[worker_index])
                    worker_index -= 1

                if not available:
                    return False

                # Use the strongest worker without a pill.
                if available[0] >= task:
                    available.popleft()

                # Otherwise, use a pill on the weakest worker.
                else:
                    if pill_count == 0:
                        return False

                    available.pop()
                    pill_count -= 1

            return True

        left = 0
        right = min(len(tasks), len(workers))

        while left < right:
            mid = (left + right + 1) // 2

            if can_assign(mid):
                left = mid
            else:
                right = mid - 1

        return left
