import pandas as pd


def 정제(df):
    결과 = df.copy()

    점수_문자 = 결과["점수"].astype("string").str.strip()
    결과 = 결과.loc[점수_문자.fillna("").ne("")]
    print(f"1단계 (빈 점수 삭제): {len(결과)}행")

    결과 = 결과.drop_duplicates(keep="first")
    print(f"2단계 (중복 삭제): {len(결과)}행")

    # 결과["반"] = 결과["반"].str.strip()
    # 결과["과목"] = 결과["과목"].str.strip()
    print(f"3단계 (공백 제거): {len(결과)}행")

    점수 = pd.to_numeric(결과["점수"], errors="coerce")
    유효 = 점수.between(0, 100) & 점수.mod(1).eq(0)
    결과 = 결과.loc[유효].copy()
    결과["점수"] = 점수.loc[유효].astype("int64")
    print(f"4단계 (유효 점수만 남기기): {len(결과)}행")

    return 결과


def 반별평균(df):
    통계표 = df.groupby("반")["점수"].agg(
        개수="count",
        평균="mean",
        중앙값="median",
        최댓값="max",
    ).round(2)

    print(통계표.to_string(float_format=lambda 값: f"{값:.2f}"))
    return 통계표["평균"].to_dict()
