$newStatement = Import-Csv .\AMEX.csv
$mapping = @{}
Import-csv .\Mapping.csv | ForEach-Object {
    try {
            $mapping.Add($_.Description, $_.Reference)
    }
    catch {
        <#Do this if a terminating exception happens#>
    }

}
$i = 0
foreach($line in $newStatement){
    if($mapping.($line.Description)){
       $line.Reference = $mapping.($line.Description)
    }
    $newStatement[$i].Reference = $line.Reference
    $newStatement[$i].Amount = -$line.Amount
    $i++
}
$newStatement | Export-Csv .\MappedStatement.csv
