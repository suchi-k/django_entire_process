from django.db import models

# Create your models here.

class School(models.Model):
    Name = models.CharField(max_length=100)
    phone_Number = models.IntegerField()
    Gender = models.CharField(max_length=3)
    subject = models.CharField(max_length=6)

    def __str__(self):
        return  self.Name

# orm some functions is there 
# contains it will check matching value that is case sentive for example capital letter is there 
# we will give small letter that its not coming the record
# i_contains its will check not matching value its only observe letter is there or not its insentitive
# for example we dont know name that time you will write alteast letter in that name easily find its will be
# show the records its ignore case sentive means matching value we will give half letter its showing 
# sentive
'''startwith means we will starting letter of the name for Ex capital letter is there we mustand should write caplital only otherwise record is not coming
endswith means we will write last letter of the name for Ex matches the keys 
istartwith  means we will written all records
iendswith means we will written all records
whenever get_query_set is there that time we dont mention querset orm
IN django add filters means that we will import django filters and filterBackend
one varaible is filterBackend another one is filterfields
sorting means after path we will write query parameters we write (-)symbol before username that time
names is sorting means reverse way without reverse that time we will write username
searchfilter also same we will write varaible search_fields and whatever filelds you want multiple fields its working
ordering its will default alphabetical way ascending order
'''