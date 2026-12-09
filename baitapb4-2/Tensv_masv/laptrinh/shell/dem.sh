nano "nhap tu can tim "
read tu 
dem=$(gred -o -w "$tu" "../Linux/baiso1/tonghop.csv" | wc-l)
if["$dem" -eq 0] then 
   echo"file csv ko chua tu do"
else
   echo"file csv co tu do "
fi
