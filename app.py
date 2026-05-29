import streamlit as st
import requests

# Page title
st.set_page_config(page_title="Multi API Dashboard", layout="wide")

st.title("🌍 Multi API Dashboard")

# =========================================
# WEATHER SECTION
# =========================================

st.header("🌦 Weather Dashboard")

city = st.text_input("Enter City Name", "Hyderabad")

weather_url = f"https://wttr.in/{city}?format=j1"

headers = {
    "User-Agent": "Mozilla/5.0"
}

try:
    weather_response = requests.get(weather_url, headers=headers)
    weather_data = weather_response.json()

    current = weather_data["current_condition"][0]

    temp = current["temp_C"]
    humidity = current["humidity"]
    weather = current["weatherDesc"][0]["value"]
    wind = current["windspeedKmph"]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Temperature", f"{temp} °C")
    col2.metric("Humidity", f"{humidity}%")
    col3.metric("Climate", weather)
    col4.metric("Wind Speed", f"{wind} km/h")

except:
    st.error("Unable to fetch weather data")



# =========================================
# NEWS SECTION
# =========================================

st.header("📰 Latest Technology News")

news_url = "https://gnews.io/api/v4/top-headlines?category=technology&lang=en&country=in&max=5&apikey=fbaf120ae710969428b4386070b45f25"

try:
    news_response = requests.get(news_url)
    news_data = news_response.json()

    articles = news_data.get("articles", [])

    for article in articles:

        title = article.get("title", "No Title")

        description = article.get("description")

        content = article.get("content")

        url = article.get("url")

        image = article.get("image")

        # Show image if available
        if image:
            st.image(image, width=500)

        # Show title
        st.subheader(title)

        # Show description or content
        if description:
            st.write(description)

        elif content:
            st.write(content)

        else:
            st.write("No content available")

        # Show article link
        if url:
            st.markdown(f"[Read Full Article]({url})")

        st.write("---")

except Exception as e:
    st.error("Unable to fetch news data")
    st.write(e)



# =========================================
# CURRENCY SECTION
# =========================================

st.header("💱 Currency Exchange Rates")

currency_url = "https://open.er-api.com/v6/latest/USD"

try:
    currency_response = requests.get(currency_url)
    currency_data = currency_response.json()

    rates = currency_data["rates"]

    inr = rates["INR"]
    eur = rates["EUR"]
    gbp = rates["GBP"]
    jpy = rates["JPY"]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("USD → INR", inr)
    c2.metric("USD → EUR", eur)
    c3.metric("USD → GBP", gbp)
    c4.metric("USD → JPY", jpy)

except:
    st.error("Unable to fetch currency data")