import matplotlib.pyplot as plt
import numpy as np

# # ce = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# # years = [11, 21, 13, 41, 15, 61, 17, 81, 19]

# # fig, ax = plt.subplots()

# # ax.plot(years, ce)
# # plt.title("This is the Export data")

# # plt.show()


# import matplotlib.pyplot as plt
# import numpy as np

# ce = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# years = [2010, 2011, 2012, 2013, 2014,
#          2015, 2016, 2017, 2018, 2019]

# medicin = [11, 12, 13, 14, 15, 16, 17, 18, 19, 20]

# fig = plt.figure()

# ax = fig.add_subplot(1, 1, 1)

# ax.plot(years, ce)
# ax.plot(years, medicin)

# ax.set_xlabel("Years")
# ax.set_ylabel("Amount (Million US$)")

# xvals = np.arange(2010, 2020, 2)
# yvals = np.linspace(1, 20, 10)

# ax.set_xticks(xvals)
# ax.set_yticks(range(0, 22, 2))

# ax.set_title("This is the Export Data")
# plt.title("LCI Export in last 12 years")
# plt

# plt.show()

chemical_exports = [0.810, 0.831, 0.895, 0.91, 0.915, 0.926, 0.945, 0.931, 0.919, 0.921, 0.920, 0.919]
years = [2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021]

medicine_exports = [0.791, 0.818, 0.832, 0.816, 0.840, 0.833, 0.835, 0.838, 0.842, 0.910, 0.930, 0.940]


fig = plt.figure(figsize=(12,6))
ax = fig.add_subplot()

ax.plot(years,chemical_exports, label="Chemicals", marker='o', c='b', ls='-', lw=2)
ax.plot(years,medicine_exports, label="Medicines", marker='x', c='r', ls=':', lw=2)

ax.set_xlabel("Years")
ax.set_ylabel("Amount (Million US$)")


xvals = np.arange(2011, 2022, 2)
yvals = np.linspace(0.80, 0.98, 10)
ax.set_xticks(xvals)
ax.set_yticks(yvals)


plt.title("LCI Exports in last 12 years")

plt.legend(loc='best')

plt.annotate("Peak of Chemical Exports", xy=(2016,0.95))

plt.grid(True)

plt.style.use('default')
plt.savefig("mychart.png") # can use .pdf, .ps, .eps, .svg formats
plt.show()