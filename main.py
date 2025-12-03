import uvicorn
def main():
    print("Hello from fastapi-dashboard!")
    uvicorn.run("app.app:app", host="0.0.0.0", port=8088, reload=True)


if __name__ == "__main__":
    main()
