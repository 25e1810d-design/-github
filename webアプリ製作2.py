import streamlit as st
import pandas as pd
from datetime import time,date
#支出データの保存　保存するための箱
if "expenses" not in st.session_state:
    st.session_state.expenses = []
#収入データの保存　panndasを使って表を作るように命令
if "incomes" not in st.session_state:
    st.session_state.incomes = pd.DataFrame(
        columns=["勤務日", "出勤", "退勤", "勤務時間", "休憩時間", "給料"])
page = st.sidebar.radio(
    "メニュー",
    ["🏠 給料計算・収入管理", "💸 支出管理"]) 
if page == "🏠 給料計算・収入管理":
 st.title('バイト給料計算')
 st.write('時給と勤務時間を入力して、今月の給料を計算しよう')
 st.subheader("① 勤務情報の入力")
 hourly_wage = st.number_input(
 "時給（円）",
 min_value=0,
 value=1100,
 step=50 )
 start_time = st.time_input(
 "出勤時間",
 value=time(17, 0))
 end_time = st.time_input(
 "退勤時間",
 value=time(23, 0) )
 break_time = st.number_input(
 "休憩時間（分）",
 min_value=0,
 value=60,
 step=15)
 work_date = st.date_input(
    "勤務日",
    value=date.today())

# 勤務時間を分単位で計算
 start_minutes = start_time.hour * 60 + start_time.minute
 end_minutes = end_time.hour * 60 + end_time.minute

# 日付をまたぐ勤務にも対応
 work_minutes = end_minutes - start_minutes

 if work_minutes <= 0:
    work_minutes += 24 * 60
# 休憩時間を引く
 actual_minutes = work_minutes - break_time

 if actual_minutes <= 0:
    st.error("勤務時間より休憩時間が長くなっています。")
 else:
    # 給料計算
    salary = hourly_wage * actual_minutes / 60
#働いた分×時給÷６０
    # 結果表示
    st.subheader("② 計算結果")
#画面を横に二列に分ける
    col1, col2 = st.columns(2)
#netricは数値を見やすく表示する命令
#f"は文字列の中に変数を埋め込むときに使う
    col1.metric(
        "勤務時間",
        f"{actual_minutes // 60}時間{actual_minutes % 60}分")
#0fは小数点以下を０桁にする
    col2.metric(
        "今日の給料",
        f"{salary:,.0f}円")

    st.success("給料の計算が完了しました！")
    st.subheader("③ 勤務記録")
#ボタンを作る
    if st.button("この勤務を記録する", type="primary"):
#％Mは時間表記にする　rounnd salaryは小数点以下四捨五入
        new_record = pd.DataFrame([{
            "勤務日": work_date,
            "出勤": start_time.strftime("%H:%M"),
            "退勤": end_time.strftime("%H:%M"),
            "勤務時間": f"{actual_minutes // 60}時間{actual_minutes % 60}分",
            "休憩時間": break_time,
            "給料": round(salary)
        }])
#複数のデータを結合する　ignore _indexは行番号を振りなおす
        st.session_state.incomes = pd.concat(
            [st.session_state.incomes, new_record],
            ignore_index=True)

        st.success("勤務記録を保存しました！")

    st.divider()

    # ④ 過去の勤務記録
    st.subheader("④ 過去の勤務記録")

    if not st.session_state.incomes.empty:

        st.dataframe(
            st.session_state.incomes,
            use_container_width=True,
            hide_index=True)
    else:
        st.info("まだ勤務記録がありません。")
elif page == "💸 支出管理":

    st.header("💸 支出管理")
    st.write("毎日の支出を記録しよう！")
    st.divider()
    # ① 支出の入力
    st.subheader("① 支出を入力")

    # 日付
    expense_date = st.date_input(
        "支出した日",
        value=date.today())
     # カテゴリー
    category = st.selectbox(
        "カテゴリー",
        ["遊び", "部活", "食費", "買い物", "その他"])

    # 内容
    detail = st.text_input(
        "使った内容",
        placeholder="例：友達とランチ")
     # 金額
    amount = st.number_input(
        "金額（円）",
        min_value=0,
        value=0,
        step=100)
    if st.button("支出を登録する", type="primary"):

        if amount > 0:
            expense = {
                "日付": expense_date,
                "カテゴリー": category,
                "内容": detail,
                "金額": amount}

            st.session_state.expenses.append(expense)

            st.success("支出を登録しました！")

        else:
            st.error("金額を入力してください。")
    st.divider()    
    st.subheader("② 支出一覧")
    #データの個数を数える　一件以上で以下の処理実行
    if len(st.session_state.expenses) > 0:

        # データを表にする
        import pandas as pd

        df = pd.DataFrame(st.session_state.expenses)

        st.dataframe(
            df,
            use_container_width=True,#画面の横幅を合わせる
            hide_index=True#左の行番号を隠す
            )
        # 支出合計
        total_expense = sum(
            item["金額"] for item in st.session_state.expenses)

        st.metric(
            "支出合計",
            f"{total_expense:,}円"
        )


