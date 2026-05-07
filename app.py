from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# --- Phần 1: 台中市十大易肇事路段 ---
@app.route('/road')
def road():
    url = "https://datacenter.taichung.gov.tw/swagger/OpenData/a1b899c0-511f-4e3d-b22b-814982a97e41"
    try:
        response = requests.get(url)
        data = response.json()
        return render_template('road.html', roads=data)
    except:
        return "無法取得資料 (Không thể lấy dữ liệu)"

# --- Phần 2: 天氣查詢 ---
@app.route('/weather', methods=['GET', 'POST'])
def weather():
    weather_info = None
    if request.method == 'POST':
        city = request.form.get('city')
        # 使用老師投影片提供的 API Key
        auth_key = "rdec-key-123-45678-011121314"
        url = f"https://opendata.cwa.gov.tw/api/v1/rest/datastore/F-C0032-001?Authorization={auth_key}&locationName={city}&format=JSON"
        
        try:
            res = requests.get(url)
            data = res.json()
            if data['success'] == 'true' and data['records']['location']:
                loc = data['records']['location'][0]
                weather_info = {
                    'name': loc['locationName'],
                    'wx': loc['weatherElement'][0]['time'][0]['parameter']['parameterName'],
                    'pop': loc['weatherElement'][1]['time'][0]['parameter']['parameterName']
                }
        except:
            pass
            
    return render_template('weather.html', weather=weather_info)

if __name__ == '__main__':
    app.run()