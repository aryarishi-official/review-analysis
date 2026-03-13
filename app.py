from flask import Flask, request, jsonify, send_file
from databasee import get_db_connection, save_review
from sentiment import analyze_sentiment 
import sqlite3
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
app = Flask(__name__)
@app.route('/submit_review', methods=['POST'])
def submit_review():
    data = request.get_json()
    review = data.get('review')
    if not review:
        return jsonify({'error': 'Review is required'}), 400
    result = analyze_sentiment(review)
    sentiment= result['sentiment']
    score= result['score']
    print(score)
    save_review(review, sentiment,score)
    return jsonify({
        'review': review,
        'sentiment': sentiment,
        'score': score,
        'message': 'Review submitted successfully'
        
    }), 200
@app.route('/reviews')
def get_reviews():

    conn=get_db_connection()
    df = pd.read_sql_query("SELECT * FROM reviews", conn)

    conn.close()

    return jsonify(df.to_dict(orient="records"))
@app.route('/stats', methods=['GET'])
def stats():    
    conn=get_db_connection()
    df=pd.read_sql_query("SELECT * from reviews", conn)
    print(df)
    count=df['sentiment'].value_counts()
    mean_score=df['score'].mean().round(2)
    percentages = np.round(count.values / np.sum(count.values) * 100,2)
    percent_dict = dict(zip(count.index, percentages))
    conn.close()
    return jsonify({
        "sentiment_count": count.to_dict(),
        "sentiment_percentages": percent_dict,
        "mean_score": mean_score
    }), 200
@app.route('/chart', methods=['GET'])
def chart():
    conn=get_db_connection()
    df=pd.read_sql_query("SELECT * from reviews", conn)
    count=df['sentiment'].value_counts()
    label=count.index
    values=count.values
    mean_score=df['score'].mean()
    print(mean_score)
   
    bars=plt.bar(label,values,color=['green', 'red', 'blue'])
    
    plt.title('Sentiment Distribution')
    plt.xlabel('Sentiment')
    plt.ylabel('Count')
    plt.axhline(mean_score, color="blue", linestyle="--", label="Average Sentiment Score")
    plt.legend()

    plt.savefig('charts/sentiment_chart.png')
    conn.close()
    plt.close() 
    return send_file('charts/sentiment_chart.png'), 200
    
if __name__ == '__main__':
    app.run(debug=True)