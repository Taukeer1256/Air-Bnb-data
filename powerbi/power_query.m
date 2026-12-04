// Create a text parameter DataFolder pointing to data/processed (no trailing slash).
// Create a blank query named LoadCsv, paste this function:
(name as text) as table => let
 Source = Csv.Document(File.Contents(DataFolder & "/" & name & ".csv"),[Delimiter=",",Encoding=65001,QuoteStyle=QuoteStyle.Csv]),
 Headers = Table.PromoteHeaders(Source,[PromoteAllScalars=true]),
 BlankToNull = Table.ReplaceValue(Headers,"",null,Replacer.ReplaceValue,Table.ColumnNames(Headers))
in BlankToNull
// Create six queries using the expressions below separately.
// Listings
Table.TransformColumnTypes(LoadCsv("Listings"), {{"price", type number},{"rating", type number},{"accommodates", Int64.Type},{"availability_365", Int64.Type},{"number_of_reviews", Int64.Type},{"latitude", type number},{"longitude", type number}}, "en-US")
// Calendar
Table.TransformColumnTypes(LoadCsv("Calendar"), {{"date", type date},{"available_flag", Int64.Type},{"calendar_price", type number}}, "en-US")
// Reviews
Table.TransformColumnTypes(LoadCsv("Reviews"), {{"date", type date}}, "en-US")
// Hosts
Table.TransformColumnTypes(LoadCsv("Hosts"), {{"superhost", Int64.Type}}, "en-US")
// Dates
Table.TransformColumnTypes(LoadCsv("Dates"), {{"date", type date},{"year", Int64.Type},{"month", Int64.Type},{"weekend", type logical}}, "en-US")
// Locations
Table.TransformColumnTypes(LoadCsv("Locations"), {}, "en-US")