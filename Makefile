.PHONY: test install run

install:
	/opt/homebrew/Caskroom/miniconda/base/envs/webapp/bin/pip install -r requirements.txt

test:
	PYTHONPATH=. /opt/homebrew/Caskroom/miniconda/base/envs/webapp/bin/pytest tests/ -v

run:
	/opt/homebrew/Caskroom/miniconda/base/envs/webapp/bin/python app.py
