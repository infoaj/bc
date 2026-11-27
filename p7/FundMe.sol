// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

// Actual Chainlink NPM Import
import "@chainlink/contracts/src/v0.8/shared/interfaces/AggregatorV3Interface.sol";

// Price Converter Library
library PriceConverter {

    // ETH price with 2 decimal precision
    function getPrice(
        AggregatorV3Interface priceFeed
    ) internal view returns (uint256) {

        (, int256 answer,,,) = priceFeed.latestRoundData();

        require(answer > 0, "Invalid price");

        uint8 feedDecimals = priceFeed.decimals();

        if (feedDecimals >= 2) {
            return uint256(answer) / (10 ** (feedDecimals - 2));
        } else {
            return uint256(answer) * (10 ** (2 - feedDecimals));
        }
    }

    // ETH to USD conversion
    function getConversionRate(
        uint256 ethAmount,
        AggregatorV3Interface priceFeed
    ) internal view returns (uint256) {

        uint256 ethPrice = getPrice(priceFeed);

        return (ethAmount * ethPrice) / 1e18;
    }
}

// Main Contract
contract FundMe {

    using PriceConverter for uint256;

    AggregatorV3Interface private priceFeed;

    address public owner;

    // $5 with 2 decimal precision
    uint256 public minimumUsd = 500;

    mapping(address => uint256) public addressToAmountFunded;

    address[] public funders;

    // Constructor
    constructor() {
        owner = msg.sender;

        priceFeed = AggregatorV3Interface(
            0x694AA1769357215DE4FAC081bf1f309aDC325306
        );
    }

    // Modifier
    modifier onlyOwner() {
        require(msg.sender == owner, "Not owner");
        _;
    }

    // Fund
    function fund() public payable {

        require(
            msg.value.getConversionRate(priceFeed) >= minimumUsd,
            "Minimum $5 required"
        );

        if (addressToAmountFunded[msg.sender] == 0) {
            funders.push(msg.sender);
        }

        addressToAmountFunded[msg.sender] += msg.value;
    }

    // ETH Price (scaled by 100)
    function getPrice() public view returns (uint256) {
        return PriceConverter.getPrice(priceFeed);
    }

    // ETH Price formatted with decimal point
    function getPriceFormatted() public view returns (string memory) {

        uint256 price = getPrice();

        uint256 dollars = price / 100;
        uint256 cents = price % 100;

        return string(
            abi.encodePacked(
                toString(dollars),
                ".",
                cents < 10 ? "0" : "",
                toString(cents)
            )
        );
    }

    // Convert uint256 to string
    function toString(uint256 value) public pure returns (string memory) {

        if (value == 0) {
            return "0";
        }

        uint256 temp = value;
        uint256 digits;

        while (temp != 0) {
            digits++;
            temp /= 10;
        }

        bytes memory buffer = new bytes(digits);

        while (value != 0) {
            digits--;

            buffer[digits] = bytes1(
                uint8(48 + value % 10)
            );

            value /= 10;
        }

        return string(buffer);
    }

    // Conversion Rate
    function getConversionRate(
        uint256 ethAmount
    ) public view returns (uint256) {

        return PriceConverter.getConversionRate(
            ethAmount,
            priceFeed
        );
    }

    // Funder Amount
    function getAddressToAmountFunded(
        address funder
    ) public view returns (uint256) {

        return addressToAmountFunded[funder];
    }

    // Funder by index
    function getFunder(uint256 index) public view returns (address) {
        return funders[index];
    }

    // Funder Count
    function getFunderCount() public view returns (uint256) {
        return funders.length;
    }

    // Contract Balance
    function getBalance() public view returns (uint256) {
        return address(this).balance;
    }

    // Withdraw
    function withdraw() public onlyOwner {

        for (uint256 i = 0; i < funders.length; i++) {
            address funder = funders[i];

            addressToAmountFunded[funder] = 0;
        }

        funders = new address[](0);

        uint256 balance = address(this).balance;

        (bool success, ) = payable(owner).call{value: balance}("");

        require(success, "Withdraw failed");
    }

    // Change Minimum
    function setMinimumUsd(
        uint256 newMinimumUsd
    ) public onlyOwner {

        minimumUsd = newMinimumUsd;
    }

    // Transfer Ownership
    function transferOwnership(
        address newOwner
    ) public onlyOwner {

        require(newOwner != address(0), "Invalid owner");

        owner = newOwner;
    }

    // Receive ETH
    receive() external payable {}

    // Fallback
    fallback() external payable {}
}

// Force ETH Demonstration Contract
contract ForceSend {

    constructor() payable {}

    function forceSend(address payable target) public {
        selfdestruct(target);
    }
}
