// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract StudentData {
    struct Student {
        uint256 id;
        string name;
        uint256 age;
        string course;
    }

    Student[] private students;

    event StudentAdded(uint256 id, string name);
    event FallbackCalled(address indexed caller);

    function addStudent(
        uint256 id,
        string calldata name,
        uint256 age,
        string calldata course
    ) external {
        students.push(Student(id, name, age, course));
        emit StudentAdded(id, name);
    }

    function getStudent(uint256 index)
        external
        view
        returns (uint256 id, string memory name, uint256 age, string memory course)
    {
        require(index < students.length, "Student not found");
        Student storage student = students[index];
        return (student.id, student.name, student.age, student.course);
    }

    function getStudentCount() external view returns (uint256) {
        return students.length;
    }

    // Called when calldata does not match any function; accepts no Ether.
    fallback() external {
        emit FallbackCalled(msg.sender);
    }
}
