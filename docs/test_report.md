# Test Report – Climate Monitoring API

## 1. Purpose

The purpose of testing is to verify that the Climate Monitoring API correctly handles valid and invalid measurements for outside temperature, inside temperature, inside humidity and inside pressure.

The tests cover input validation, measurement business rules, HTTP responses and the retrieval of stored outside temperature measurements.

## 2. Test Approach

I implemented API tests and unit tests using unittest, pytest and FastAPI TestClient. API tests verify HTTP status codes, response content and error messages. Unit tests verify model validation and business logic.


## 3. API Test Cases

### 3.1 Outside Temperature

**File:** `test_outside_temperature.py`

| Test ID | Test case | Test data | Expected result | Status |
|---|---|---|---|---|
| TC-01 | Add valid measurement | 22.5°C | 201, correct response body | OK |
| TC-02 | Invalid location | inside | 422, invalid location message | OK |
| TC-03 | Invalid type | pressure | 422, invalid type message | OK |
| TC-04 | Invalid measurement | Empty string | 422 | OK |
| TC-05 | Get latest measurement without data | Empty repository | 404 | OK |
| TC-06 | Get latest measurement with data | 22.5°C | 200, correct measurement | OK |

### 3.2 Inside Temperature

**File:** `test_inside_temperature.py`

| Test ID | Test case | Test data | Expected result | Status |
|---|---|---|---|---|
| TC-07 | Add valid measurement | 22.5°C | 201, correct response body | OK |
| TC-08 | Invalid type | pressure | 422, invalid type message | OK |
| TC-09 | Invalid location | outside | 422, invalid location message | OK |
| TC-10 | Invalid measurement | Empty string | 422 | OK |

### 3.3 Inside Humidity

**File:** `test_humidity.py`

| Test ID | Test case | Test data | Expected result | Status |
|---|---|---|---|---|
| TC-11 | Add valid measurement | 22% | 201, correct response body | OK |
| TC-12 | Invalid type | temperature | 422, invalid type message | OK |
| TC-13 | Invalid location | outside | 422, invalid location message | OK |
| TC-14 | Invalid measurement | Empty string | 422 | OK |

### 3.4 Inside Pressure

**File:** `test_pressure.py`

| Test ID | Test case | Test data | Expected result | Status |
|---|---|---|---|---|
| TC-15 | Add valid measurement | 50 hPa | 201, correct response body | OK |
| TC-16 | Invalid type | temperature | 422, invalid type message | OK |
| TC-17 | Invalid location | outside | 422, invalid location message | OK |
| TC-18 | Invalid measurement | Empty string | 422 | OK |

## 4. Unit Test Cases

### 4.1 Outside Temperature

**File:** `test_outside_measurement_service.py`

| Test ID | Test case | Test data | Expected result | Status |
|---|---|---|---|---|
| TC-19 | Add valid measurement | 22.5°C | Returns expected measurement | OK |
| TC-20 | Empty timestamp | Empty string | ValidationError | OK |
| TC-21 | Negative temperature | -22.5°C | Returns expected measurement | OK |
| TC-22 | Invalid unit | hPa | ValueError | OK |

### 4.2 Inside Temperature

**File:** `test_inside_measurement_service.py`

| Test ID | Test case | Test data | Expected result | Status |
|---|---|---|---|---|
| TC-23 | Add valid measurement | 22.5°C | Returns expected measurement | OK |
| TC-24 | Empty timestamp | Empty string | ValidationError | OK |
| TC-25 | Negative temperature | -22.5°C | ValueError | OK |
| TC-26 | Invalid unit | hPa | ValueError | OK |

### 4.3 Inside Humidity

**File:** `test_humidity_service.py`

| Test ID | Test case | Test data | Expected result | Status |
|---|---|---|---|---|
| TC-27 | Add valid measurement | 10% | Returns expected measurement | OK |
| TC-28 | Empty timestamp | Empty string | ValidationError | OK |
| TC-29 | Invalid location | outside | ValueError | OK |
| TC-30 | Invalid unit | hPa | ValueError | OK |
| TC-31 | Humidity above 100% | 105% | ValueError | OK |
| TC-32 | Negative humidity | -10% | ValueError | OK |

### 4.4 Inside Pressure

**File:** `test_pressure_service.py`

| Test ID | Test case | Test data | Expected result | Status |
|---|---|---|---|---|
| TC-33 | Add valid measurement | 10 hPa | Returns expected measurement | OK |
| TC-34 | Empty timestamp | Empty string | ValidationError | OK |
| TC-35 | Invalid location | outside | ValueError | OK |
| TC-36 | Invalid unit | % | ValueError | OK |
| TC-37 | Negative pressure | -10 hPa | ValueError | OK |

## 5. Test Execution

Run all tests from the project root:

```powershell
python -m pytest -v
```

Run API tests or unit tests separately:

```powershell
python -m pytest tests/api_tests -v
python -m pytest tests/unit_tests -v
```

The backend server and ClimateRelay do not need to be running.

## 6. Test Summary

| Measurement | API tests | Unit tests | Total |
|---|---:|---:|---:|
| Outside temperature | 6 | 4 | 10 |
| Inside temperature | 4 | 4 | 8 |
| Inside humidity | 4 | 6 | 10 |
| Inside pressure | 4 | 5 | 9 |
| **Total** | **18** | **19** | **37** |

### Test Results

| Result | Number |
|---|---:|
| Total test cases | 37 |
| Executed test cases | 37 |
| Passed (OK) | 37 |
| Failed (NOK) | 0 |
| Blocked | 0 |
| Pass rate | 100% |

All 37 automated tests were executed successfully.


## 7. Conclusion

I implemented and executed 37 automated test cases covering outside temperature, inside temperature, inside humidity and inside pressure. All 18 API tests and 19 unit tests passed successfully. The results show that the tested functionality and validation rules work as expected.
