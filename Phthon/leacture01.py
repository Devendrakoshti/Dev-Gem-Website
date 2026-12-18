{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "0a08d7c3-af04-47fd-b3f4-a86ea235d1e6",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "{'watermelon', 'orange', 'banana', 'kiwi', 'mango', 'melon'}\n"
     ]
    }
   ],
   "source": [
    "fruits=[\"kiwi\",\"mango\",\"Mango\",\"melon\",\"watermelon\", \"watermelon\",\"Banana\",\"banana\",\"Orange\", \"orange\"]\n",
    "fruits_2 = [fruit.lower() for fruit in fruits]\n",
    "fruits_3=set(fruits_2)\n",
    "print(fruits_3) \n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "c7ade084-3165-4cef-b203-f4eee4d098b3",
   "metadata": {},
   "outputs": [],
   "source": [
    "d={} #empty Dictionary"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "29c228d9-71d0-40e5-adbc-defbced029c6",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "dict"
      ]
     },
     "execution_count": 4,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "type(d)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 8,
   "id": "3e49dac8-7e9c-4056-88dd-4c463929a934",
   "metadata": {},
   "outputs": [],
   "source": [
    "students={\"name\":\"sachin\",\"marks\":88,\"gradde\":\"A\", \"marks\":87,}"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 9,
   "id": "b20c2b16-8de7-41b7-8756-def4a247a0a8",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "{'name': 'sachin', 'marks': 88, 'gradde': 'A'}"
      ]
     },
     "execution_count": 9,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "students"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 10,
   "id": "a35b832e-ef98-4066-81aa-b18a53025cbb",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "'sachin'"
      ]
     },
     "execution_count": 10,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "students[\"name\"] # Search Value"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 11,
   "id": "32813516-d700-4dd3-bc21-051c5bab9b00",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "'sachin'"
      ]
     },
     "execution_count": 11,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "students.get(\"name\") # Find and get value"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 12,
   "id": "b1cb2981-d593-4832-afe9-17bf5e5059b4",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "'No value'"
      ]
     },
     "execution_count": 12,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "students.get(\"nam\", \"No value\") # We pass the default Value"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 14,
   "id": "fda0557c-92aa-4ee1-b920-d5e764976929",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "dict_keys(['name', 'marks', 'gradde'])"
      ]
     },
     "execution_count": 14,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "students.keys() # Find the all Key in Dictionary"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 16,
   "id": "d76bd7f6-b683-4dcb-8214-972156771a22",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "dict_values(['sachin', 88, 'A'])"
      ]
     },
     "execution_count": 16,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "students.values() # Find the all Value in Dictionary"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 17,
   "id": "e188b2cb-51cc-413a-9213-0d7bcc278293",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "dict_items([('name', 'sachin'), ('marks', 88), ('gradde', 'A')])"
      ]
     },
     "execution_count": 17,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "students.items() # Find key and value bothe Get in Dictionary"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 18,
   "id": "c01744d9-0642-43f2-adba-7823416d6171",
   "metadata": {},
   "outputs": [],
   "source": [
    "students[\"class\"]=12 # Add the value in Dictionary. If the key is present then the value will update."
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 19,
   "id": "aac57a15-48ec-43dc-9941-b25b3b75d0bf",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "{'name': 'sachin', 'marks': 88, 'gradde': 'A', 'class': 12}"
      ]
     },
     "execution_count": 19,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "students"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 20,
   "id": "548c8c30-1abf-4aa2-a1ee-30d7642ad37e",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "dict_keys(['name', 'marks', 'gradde', 'class'])"
      ]
     },
     "execution_count": 20,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "students.keys()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 22,
   "id": "7a16955e-86ea-4bb3-8623-6617468c9efd",
   "metadata": {},
   "outputs": [],
   "source": [
    "students.update({\"Roll No\": 125})"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 27,
   "id": "e7d27841-f59f-42fd-8473-e74ff453aa4f",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "{'name': 'sachin', 'marks': 88, 'gradde': 'A', 'class': 12, 'Roll No.': 12}"
      ]
     },
     "execution_count": 27,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "students"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 29,
   "id": "8f65f1dc-e27e-40a8-bffa-0ccc62261009",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "12"
      ]
     },
     "execution_count": 29,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "students.pop(\"Roll No.\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 30,
   "id": "94103b27-c6a8-44db-98ec-9414969cf011",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "{'name': 'sachin', 'marks': 88, 'gradde': 'A', 'class': 12}"
      ]
     },
     "execution_count": 30,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "students"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 31,
   "id": "2d753cb6-344b-4f54-9d11-03f3f16e0bbd",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "('class', 12)"
      ]
     },
     "execution_count": 31,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "students.popitem()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 32,
   "id": "e4a46188-8c3b-4d38-a49b-3f7fac56a919",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "{'name': 'sachin', 'marks': 88, 'gradde': 'A'}"
      ]
     },
     "execution_count": 32,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "students"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 33,
   "id": "94619ba8-8fdc-4921-84d6-b7d02ec0a437",
   "metadata": {},
   "outputs": [],
   "source": [
    "students.clear() # Delete the all Key and value"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 34,
   "id": "d08a00f6-3cb4-4319-93f6-beea887d9a19",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "{}"
      ]
     },
     "execution_count": 34,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "students"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 35,
   "id": "bc77d6be-c9e7-42c4-a12f-d3b3795a26dd",
   "metadata": {},
   "outputs": [],
   "source": [
    "clas=({\"Students Name\": [\"sachin\",\"rahul\",\"laxaman\", \"saurav\"],(\"marks\", \"Room\"): [89,85,74,95,55],\"Grade\":[\"a\", \"d\", \"d\", \"b\"]})"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 36,
   "id": "98b8ec5a-cfb6-4fc9-b293-11dcde62c395",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "{'Students Name': ['sachin', 'rahul', 'laxaman', 'saurav'],\n",
       " ('marks', 'Room'): [89, 85, 74, 95, 55],\n",
       " 'Grade': ['a', 'd', 'd', 'b']}"
      ]
     },
     "execution_count": 36,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "clas"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 38,
   "id": "1af44f61-a28d-4f62-99a0-1e1f1a11cae1",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "3"
      ]
     },
     "execution_count": 38,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "len(clas)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 39,
   "id": "f3c8b6e8-f331-4d06-bce5-16cb9edc677f",
   "metadata": {},
   "outputs": [],
   "source": [
    "clas=({\"Students Name\": [\"sachin\",\"rahul\",\"laxaman\", \"saurav\"],\"marks\": [89,85,74,95,55],\"Grade\":[\"a\", \"d\", \"d\", \"b\"]})"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 42,
   "id": "ccec35a0-1e69-476a-be54-5307ae4d5ff7",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "'Grade'"
      ]
     },
     "execution_count": 42,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "min(clas)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 46,
   "id": "ec1ee437-4bf9-4ea7-90af-9ee2d755fd03",
   "metadata": {},
   "outputs": [
    {
     "data": {
      "text/plain": [
       "'Grade'"
      ]
     },
     "execution_count": 46,
     "metadata": {},
     "output_type": "execute_result"
    }
   ],
   "source": [
    "min(clas)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 47,
   "id": "f112b129-6a95-497f-b222-d51315964772",
   "metadata": {},
   "outputs": [],
   "source": [
    "#python we use a 2 Loop While and for loop"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 48,
   "id": "810ae77e-982c-4629-b139-b5181e57be14",
   "metadata": {},
   "outputs": [],
   "source": [
    "# While in a candition base working.  "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 49,
   "id": "d4aad316-7e9c-46bd-b806-39ee8f9abd69",
   "metadata": {},
   "outputs": [],
   "source": [
    "n=0"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 65,
   "id": "38471af0-3c34-4379-a5f9-0bffa2611f95",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "0\n",
      "1\n",
      "2\n",
      "3\n",
      "4\n",
      "5\n",
      "6\n",
      "7\n",
      "8\n",
      "9\n",
      "10\n"
     ]
    }
   ],
   "source": [
    "n=0\n",
    "while n<11:\n",
    "    print(n)\n",
    "    n+=1"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "a6893293-66ce-483f-8bfb-459ecb4080a8",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "61ccc873-ee41-4517-8b44-638614399641",
   "metadata": {},
   "outputs": [],
   "source": [
    "i=1\n",
    "while i<=20:\n",
    "    if i==13:\n",
    "        break\n",
    "        print(i)\n",
    "        i+=1\n",
    "else:\n",
    "    print(\"loop over\")\n",
    "print(\"Out of loop from break\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "958c9163-2a71-47b9-96d3-b24376316db2",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "1\n",
      "2\n",
      "3\n",
      "4\n",
      "5\n",
      "6\n",
      "7\n",
      "8\n",
      "9\n",
      "10\n",
      "11\n",
      "12\n",
      "14\n",
      "15\n",
      "16\n",
      "17\n",
      "18\n",
      "19\n",
      "20\n",
      "21\n",
      "loop overview\n"
     ]
    }
   ],
   "source": [
    "i=0\n",
    "while i<=20:\n",
    "    i+=1\n",
    "    if i==13:\n",
    "        continue\n",
    "    print(i)\n",
    "else:\n",
    "    print(\"loop overview\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "490cfea1-f1f0-42d7-a12d-2a1224a6c5f1",
   "metadata": {},
   "outputs": [],
   "source": [
    "m=1\n",
    "while m<11:\n",
    "    print(\"2\", m, \"m*2\",)\n",
    "    m+=1i"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "9ad14587-99cf-4873-b3e9-67c5ca729521",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "1\n",
      "2\n",
      "3\n",
      "4\n",
      "5\n",
      "6\n",
      "7\n",
      "8\n",
      "9\n",
      "10\n"
     ]
    }
   ],
   "source": [
    "for i in range(1,11):\n",
    "    print(i)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "0d9691a0-017b-4ae6-a87a-3e7a218c5dd0",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "1\n",
      "3\n",
      "5\n",
      "7\n",
      "9\n"
     ]
    }
   ],
   "source": [
    "for i in range (1,11,2):\n",
    "    print(i)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "26e994a7-c8c9-454f-af99-8aa7a33c65df",
   "metadata": {},
   "outputs": [],
   "source": [
    "list[]\n",
    "for i in fruits:\n",
    "    lis.append(i.title())\n",
    "fruits"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "cc3225ad-b288-435e-954a-95fadb1f3160",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "9658d8a4-c6e5-4b25-a2fe-a85c229e454e",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "0b886a2e-e382-4952-b762-5394b5ed643f",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "68fbfb91-beaa-42a5-a328-0a8139bb717a",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.15.2"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
