# Member 8 – Birthday Results Analysis and Visualization

## 1. Assigned Responsibilities

- Process 500 birthday trial results.
- Calculate outcome frequencies and estimated probabilities.
- Compare exact and estimated probabilities.
- Calculate absolute and percentage errors.
- Export results to Microsoft Excel.
- Generate statistical graphs.
- Test and validate the analysis functions.

## 2. Implementation

The `birthday_analysis.py` module was developed to perform statistical analysis, probability comparison, Excel export, spreadsheet formatting and graphical visualization.

The implementation reuses the exact probability function developed by Member 5.

## 3. Generated Outputs

- birthday_test_results.xlsx
- frequency_chart.png
- probability_comparison.png
- birthday_threshold.png

The Excel workbook contains four worksheets:

- Simulation Results
- Frequency Analysis
- Probability Comparison
- Charts

## 4. Controlled Test Results

| Measurement | Result |
|---|---:|
| Total trials | 500 |
| Shared birthday outcomes | 260 |
| No shared birthday outcomes | 240 |
| Estimated probability | 52.00% |
| Exact probability | 50.7297% |
| Absolute error | 0.012703 |
| Percentage error | 2.5040% |

Controlled test data was used to verify the analysis functions independently of the simulation engine. These values are not actual Monte Carlo simulation results.

## 5. Unit Testing

The `test_birthday_analysis.py` file contains six unit tests.

| Test case | Status |
|---|---|
| Normal results | Passed |
| All shared birthdays | Passed |
| No shared birthdays | Passed |
| Empty results | Passed |
| Invalid results | Passed |
| Probability comparison | Passed |

Total tests: 6

Passed: 6

Failed: 0

## 6. Integration Status

The analysis and visualization functions have been implemented and tested using controlled test data.

Final integration with Member 6's simulation engine and Member 7's threshold analysis remains pending. Actual simulation results must be used to regenerate the final Excel workbook and relevant graphs.

## 7. Technologies Used

- Python
- Pandas
- OpenPyXL
- Matplotlib
- Microsoft Excel
- Python unittest
- Git and GitHub