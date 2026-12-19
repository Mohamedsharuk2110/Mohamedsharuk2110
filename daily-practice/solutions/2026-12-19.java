public class BinarySearch {

    public static int binarySearch(int[] nums, int target) {
        int left = 0;
        int right = nums.length - 1;

        while (left <= right) {
            // Prevents potential integer overflow compared to (left + right) / 2
            int mid = left + (right - left) / 2;

            if (nums[mid] == target) {
                return mid; // Target found
            } else if (nums[mid] < target) {
                left = mid + 1; // Search the right half
            } else {
                right = mid - 1; // Search the left half
            }
        }

        return -1; // Target not found
    }

    public static void main(String[] args) {
        // Sample Input
        int[] nums = {1, 3, 5, 7};
        int target = 5;
        System.out.println("Output: " + binarySearch(nums, target)); // Expected: 2

        // Edge Cases
        System.out.println("Not found: " + binarySearch(nums, 4));          // Expected: -1
        System.out.println("Empty array: " + binarySearch(new int[]{}, 5)); // Expected: -1
        System.out.println("Single element: " + binarySearch(new int[]{5}, 5)); // Expected: 0
    }
}
