'''
statistics.harmonic_mean()	Calculates the harmonic mean (central location) of the given data
statistics.mean()	Calculates the mean (average) of the given data
statistics.median()	Calculates the median (middle value) of the given data
statistics.median_grouped()	Calculates the median of grouped continuous data
statistics.median_high()	Calculates the high median of the given data
statistics.median_low()	Calculates the low median of the given data
statistics.mode()	Calculates the mode (central tendency) of the given numeric or nominal data
statistics.pstdev()	Calculates the standard deviation from an entire population
statistics.stdev()	Calculates the standard deviation from a sample of data
statistics.pvariance()	Calculates the variance of an entire population
statistics.variance()	Calculates the variance from a sample of data

'''
import statistics as st
data=[10,20,13,24,55]
print("Harmonic Mean=",st.harmonic_mean(data))
print("Geometric Mean=",st.geometric_mean(data))
print("Mean=",st.mean(data))
print("Median",st.median(data))
print("Mode=",st.mode(data))
print("High Median=",st.median_high(data))
print("Low Median=",st.median_low(data))
print("Standarad Deviation(Sample)=",st.stdev(data))
print("Standarad Deviation(Entire Population)=",st.pstdev(data))
print("Median Of Continuous Grouped data=",st.median_grouped(data))
print("Variance(Sample)=",st.variance(data))
print("Varaince(Entire Population)=",st.pvariance(data))