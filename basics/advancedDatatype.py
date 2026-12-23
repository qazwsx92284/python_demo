import arrow

brewing_time = arrow.utcnow()
brewing_time.to('US/Pacific')

from colelctions import namedtuple
chaiProfile = namedtuple('ChaiProfile', ['name', 'brew_time', 'temperature']) # namedtuple is a factory function for creating tuple subclasses with named fields. It returns a new subclass of tuple with named fields. The first argument is the name of the new subclass, and the second argument is a list of field names.