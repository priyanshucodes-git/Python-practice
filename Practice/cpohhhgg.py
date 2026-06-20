{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "d563a6c8",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "2\n"
     ]
    }
   ],
   "source": [
    "# count vowels\n",
    "n=input('enter here: ')\n",
    "n.lower()\n",
    "v=0\n",
    "for i in n:\n",
    "    if i in 'aeiou':\n",
    "        v+=1\n",
    "print(v)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "dd86f5da",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "j\n",
      "aj\n",
      "raj\n",
      "vraj\n",
      "ivraj\n",
      "sivraj\n"
     ]
    }
   ],
   "source": [
    "an='jarvis'\n",
    "rev=''\n",
    "for i in an:\n",
    "    rev= i + rev\n",
    "    print(rev)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "e6816e6a",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "madam palindrome\n"
     ]
    }
   ],
   "source": [
    "q=input(\"enter string\")\n",
    "q=q.lower()\n",
    "rev=q[::-1]\n",
    "if q==rev:\n",
    "    print(q,'palindrome')\n",
    "else:\n",
    "    print(q,'not palindrome')"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "e8798387",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "viraj\n"
     ]
    }
   ],
   "source": [
    "u=input('enter string')\n",
    "result=u.replace(' ','')\n",
    "print(result)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "5b20048f",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "0\n",
      "1\n",
      "loop done\n"
     ]
    }
   ],
   "source": [
    "for i in range(2):\n",
    "    print(i)\n",
    "else:\n",
    "    print('loop done')    "
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "978e6c4b",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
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
   "version": "3.14.3"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
