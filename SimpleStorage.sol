// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract SimpleStorage {

    uint256 public favoriteNumber;

    // function to store a number
    function store(uint256 _number) public returns(uint256) {
        favoriteNumber = _number;
        return _number;
    }

    // function to retrieve the number
    function retrieve() public view returns(uint256){
        return favoriteNumber;
    }
}