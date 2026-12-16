
$file = "C:\airline-flight-delay\dataset\raw\flights.csv"

$reader = New-Object System.IO.StreamReader($file)

$headers = $reader.ReadLine().Split(',')

# Identify important column positions
$depIndex = [Array]::IndexOf($headers, "DEPARTURE_DELAY")
$arrIndex = [Array]::IndexOf($headers, "ARRIVAL_DELAY")
$cancelIndex = [Array]::IndexOf($headers, "CANCELLED")
$divertIndex = [Array]::IndexOf($headers, "DIVERTED")

# Initialize counters
$missing = [long[]]::new($headers.Length)

$total = 0
$cancelled = 0
$diverted = 0
$missingDeparture = 0
$missingArrival = 0
$delayed = 0
$early = 0
$malformed = 0

while ($null -ne ($line = $reader.ReadLine())) {

    if ([string]::IsNullOrWhiteSpace($line)) {
        continue
    }

    $fields = $line.Split(',')

    if ($fields.Length -ne $headers.Length) {
        $malformed++
        continue
    }

    $total++

    # Count missing values in every column
    for ($i = 0; $i -lt $fields.Length; $i++) {
        if ([string]::IsNullOrWhiteSpace($fields[$i])) {
            $missing[$i]++
        }
    }

    # Cancellation and diversion
    if ($fields[$cancelIndex] -eq "1") {
        $cancelled++
    }

    if ($fields[$divertIndex] -eq "1") {
        $diverted++
    }

    # Departure delay analysis
    if ([string]::IsNullOrWhiteSpace($fields[$depIndex])) {
        $missingDeparture++
    }
    elseif ($fields[$depIndex] -match '^-?\d+(\.\d+)?$') {
        $delay = [double]$fields[$depIndex]

        if ($delay -gt 15) {
            $delayed++
        }

        if ($delay -lt 0) {
            $early++
        }
    }

    # Arrival delay analysis
    if ([string]::IsNullOrWhiteSpace($fields[$arrIndex])) {
        $missingArrival++
    }
}

$reader.Close()

Write-Host "`n========== DATASET AUDIT ==========" -ForegroundColor Cyan

Write-Host "Total valid records: $total"
Write-Host "Malformed records: $malformed"
Write-Host "Cancelled flights: $cancelled"
Write-Host "Diverted flights: $diverted"
Write-Host "Missing departure delays: $missingDeparture"
Write-Host "Missing arrival delays: $missingArrival"
Write-Host "Flights delayed over 15 min: $delayed"
Write-Host "Flights departed early: $early"

Write-Host "`n========== MISSING VALUES ==========" -ForegroundColor Cyan

for ($i = 0; $i -lt $headers.Length; $i++) {
    Write-Host "$($headers[$i]) : $($missing[$i])"
}
