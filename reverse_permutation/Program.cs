using System;
using System.Security.Cryptography.X509Certificates;

class Program
{
    static void Main()
    {
        string line = Console.ReadLine();
        if (string.IsNullOrEmpty(line)) return;

        int t = int.Parse(line);
        while(t-- > 0)
        {
            // 1. Read the size (N) but we don't really need to store it
            Console.ReadLine();
            // 2. Read the ACTUAL data for this specific test case
            string inputData = Console.ReadLine();
            if (inputData == null) break;
            
            // 2. Convert the string into an int array
            int[] nums = inputData.Split(' ', StringSplitOptions.RemoveEmptyEntries)
                              .Select(int.Parse)
                              .ToArray();
            var res = Solve(nums);
            Console.WriteLine(string.Join(" ", res));     
        }
    }
    public static int[] Solve(int[] n)
    {
        int pointer = 0;
        int target = n.Length;
        while (pointer < n.Length)
        {
            if(n[pointer] != target)
            {
                var targetIndex =  Array.IndexOf(n,target);
                Array.Reverse(n,pointer,targetIndex + 1 - pointer);
                break;
            }
            else
            {
                pointer++;
                target--;
            }
    
        }
        return n;
    }
}