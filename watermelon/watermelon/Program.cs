using System;
using System.Linq;

class Program
{
    static void Main()
    {

        string? inputData = Console.ReadLine();
        if (inputData != null) Solve(int.Parse(inputData));
        
    }

    static void Solve(int w)
    {
        // Read space-separated integers
        string result = "No";
        if (w%2 == 0 && w > 2) result =  "Yes";

        // Output result
        Console.WriteLine(result);
        
    }
}