#!/usr/bin/env python3
"""
Basic usage example for gradescope-ai-grader.

This example shows how to evaluate a single code submission.
"""

from gradescope_ai_grader import CodeQualityChecker, CodeQualityConfig

# Sample student code to evaluate
STUDENT_CODE = '''
#include <iostream>
using namespace std;

class linkedlist {
public:
    int d;
    linkedlist* n;

    linkedlist(int x) {
        d = x;
        n = nullptr;
    }

    void add(int x) {
        linkedlist* t = this;
        while (t->n != nullptr) {
            t = t->n;
        }
        t->n = new linkedlist(x);
    }

    void print() {
        linkedlist* t = this;
        while (t != nullptr) {
            cout << t->d << " ";
            t = t->n;
        }
        cout << endl;
    }
};

int main() {
    linkedlist* l = new linkedlist(1);
    l->add(2);
    l->add(3);
    l->print();
    return 0;
}
'''


def main():
    # Create configuration from environment variables
    # Make sure to set: AZURE_AI_ENDPOINT, AZURE_AI_API_KEY, MODEL_NAME
    config = CodeQualityConfig.from_env(
        max_points=15.0,
        language="cpp",
        assignment_context="This is a linked list implementation assignment for CS10C.",
    )

    # Create the checker
    checker = CodeQualityChecker(config)

    # Evaluate the code
    files = {"main.cpp": STUDENT_CODE}
    result = checker.evaluate_safe(files)

    # Print the results
    print("=" * 60)
    print("CODE QUALITY EVALUATION RESULT")
    print("=" * 60)
    print(result.format_feedback(config.max_points))
    print()

    # Get Gradescope-formatted output
    gradescope_test = checker.to_gradescope_test(result)
    print("=" * 60)
    print("GRADESCOPE TEST OUTPUT")
    print("=" * 60)
    print(f"Name: {gradescope_test.name}")
    print(f"Score: {gradescope_test.score}/{gradescope_test.max_score}")
    print(f"Status: {gradescope_test.status}")


if __name__ == "__main__":
    main()
